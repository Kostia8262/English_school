<?php
/**
 * Спільне для pay.php (створює рахунок) і pay-return.php (зустрічає людину
 * після шлюзу). Сам по собі файл нічого не робить: відкритий по HTTP, він
 * віддає порожню сторінку.
 */

declare(strict_types=1);

const LOG_NAME  = 'pay-errors.log';
const SITE_URL  = 'https://fluent-fox.site';
const TIMEOUT   = 10;              // секунд на шлюз
const ORDER_TTL = 14 * 86400;      // скільки тримаємо записку про рахунок
const ORDER_RE  = '/^ff-\d{8}-\d{6}-[0-9a-f]{6,16}$/';

/** Каталог поруч із pay-config.php: на рівень вище за public_html. */
function private_dir(): string
{
    return dirname(__DIR__, 2);
}

function log_problem(string $line): void
{
    @file_put_contents(private_dir() . '/' . LOG_NAME,
                       date('c') . ' ' . $line . "\n", FILE_APPEND | LOCK_EX);
}

/** Запит до шлюзу: [код, тіло, помилка]. Редиректи не слідуємо: шлюзи їх не шлють. */
function http_call(string $method, string $url, ?string $body, array $headers): array
{
    $ch = curl_init($url);
    if ($method === 'POST') {
        curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => (string) $body]);
    }
    curl_setopt_array($ch, [
        CURLOPT_HTTPHEADER     => $headers,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => TIMEOUT,
        CURLOPT_CONNECTTIMEOUT => 5,
    ]);
    $out  = curl_exec($ch);
    $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $err  = curl_error($ch);
    curl_close($ch);
    if ($out === false) {
        return [0, '', $err !== '' ? $err : 'network error'];
    }
    return [$code, (string) $out, ''];
}

function post_json(string $url, string $body, array $headers): array
{
    return http_call('POST', $url, $body, $headers);
}

/**
 * Підпис WayForPay: HMAC-MD5 на merchantSecretKey по полях, з'єднаних «;».
 * Порядок полів і їхній склад — з документації шлюзу; він же відтворений у
 * `sign()` в my_computer_new/sites/<сайт>/server/wayforpay.js, і зійтися вони
 * зобов'язані символ у символ: акаунт мерчанта той самий.
 */
function wfp_sign(string $secret, array $fields): string
{
    return hash_hmac('md5', implode(';', $fields), $secret);
}


// ── повернення зі шлюзу ──────────────────────────────────────────────────────

/** Адреса, на яку шлюз повертає людину: за нею впізнаємо рахунок. */
function return_url(string $order_ref): string
{
    return SITE_URL . '/api/pay-return.php?order=' . rawurlencode($order_ref);
}

function orders_dir(): string
{
    return private_dir() . '/pay-orders';
}

/**
 * Записка про створений рахунок: шлюз, номер рахунку в шлюзі, мова. Ні суми,
 * ні імені, ні призначення тут немає — для перевірки вони не потрібні.
 */
function order_save(string $ref, string $provider, string $invoice_id, bool $is_ru): bool
{
    $dir = orders_dir();
    if (!is_dir($dir) && !@mkdir($dir, 0700, true) && !is_dir($dir)) {
        log_problem('не створився каталог pay-orders');
        return false;
    }
    foreach (glob($dir . '/ff-*.json') ?: [] as $old) {
        if (time() - (int) @filemtime($old) > ORDER_TTL) {
            @unlink($old);
        }
    }
    $row = ['provider' => $provider, 'invoice' => $invoice_id, 'lang' => $is_ru ? 'ru' : 'uk'];
    if (@file_put_contents($dir . '/' . $ref . '.json', json_encode($row), LOCK_EX) === false) {
        log_problem('не записалась записка про рахунок ' . $ref);
        return false;
    }
    return true;
}

function order_load(string $ref): ?array
{
    if (preg_match(ORDER_RE, $ref) !== 1) {
        return null;
    }
    $row = json_decode((string) @file_get_contents(orders_dir() . '/' . $ref . '.json'), true);
    return is_array($row) ? $row : null;
}

/**
 * Що сталося з оплатою — словом самого шлюзу, а не тим, що прийшло разом із
 * людиною. «paid» — лише коли шлюз каже, що гроші прийнято; «wait» — оплата
 * ще йде; «none» — шлюз відповів, що оплати немає: скасували, банк відмовив,
 * термін вийшов. «error-код» — спитати не вдалося, про гроші нічого не знаємо:
 * людина бачить ту саму сторінку, а код лишається в адресі й у журналі.
 * $http підміняє запит у тесті.
 */
function order_status(array $cfg, string $ref, array $row, callable $http): string
{
    if (($row['provider'] ?? '') === 'mono') {
        $token = (string) ($cfg['mono_token'] ?? '');
        $id    = (string) ($row['invoice'] ?? '');
        if ($token === '' || $id === '') {
            return 'error-config';
        }
        [$code, $body, $err] = $http('GET',
            'https://api.monobank.ua/api/merchant/invoice/status?invoiceId=' . rawurlencode($id),
            null, ['X-Token: ' . $token]);
        $json = json_decode($body, true);
        if ($err !== '' || $code !== 200 || !is_array($json) || ($json['invoiceId'] ?? '') !== $id) {
            log_problem(sprintf('статус MonoPay %s: %d %s', $ref, $code, $err));
            return 'error-' . $code;
        }
        return ['success' => 'paid', 'hold' => 'wait', 'processing' => 'wait'][$json['status'] ?? ''] ?? 'none';
    }

    if (($row['provider'] ?? '') === 'wfp') {
        $merchant = (string) ($cfg['wfp_merchant'] ?? '');
        $secret   = (string) ($cfg['wfp_secret'] ?? '');
        if ($merchant === '' || $secret === '') {
            return 'error-config';
        }
        [$code, $body, $err] = $http('POST', 'https://api.wayforpay.com/api', (string) json_encode([
            'transactionType'   => 'CHECK_STATUS',
            'merchantAccount'   => $merchant,
            'orderReference'    => $ref,
            'merchantSignature' => wfp_sign($secret, [$merchant, $ref]),
            'apiVersion'        => 1,
        ]), ['Content-Type: application/json']);
        $json = json_decode($body, true);
        if ($err !== '' || $code !== 200 || !is_array($json)
            || ($json['orderReference'] ?? '') !== $ref || ($json['transactionStatus'] ?? '') === '') {
            $reason = is_array($json) ? (string) ($json['reasonCode'] ?? '') : '';
            log_problem(sprintf('статус WayForPay %s: %d %s %s', $ref, $code, $err, $reason));
            return 'error-' . (preg_match('/^\d{1,6}$/', $reason) ? $reason : $code);
        }
        return [
            'Approved'            => 'paid',
            'WaitingAuthComplete' => 'wait',
            'InProcessing'        => 'wait',
            'Pending'             => 'wait',
        ][$json['transactionStatus'] ?? ''] ?? 'none';
    }

    return 'error-config';
}

/** Куди вести людину. Сторінка «оплату отримано» — тільки на 'paid'. */
function return_page(string $status, bool $is_ru): string
{
    $query = array_filter([
        'lang'  => $is_ru ? 'ru' : '',
        'check' => str_starts_with($status, 'error-') ? substr($status, 6) : '',
    ], fn (string $v): bool => $v !== '');
    return ($status === 'paid' ? '/oplata-uspih.html' : '/oplata-ne-pidtverdzheno.html')
         . ($query === [] ? '' : '?' . http_build_query($query));
}
