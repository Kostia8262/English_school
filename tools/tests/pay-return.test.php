<?php
// php tools/tests/pay-return.test.php — що бачить людина після шлюзу. Без
// жодного запиту в банк: відповіді шлюзів підставлені. Лежить у tools/, бо
// tools/ деплой на хостинг не везе.
declare(strict_types=1);

require __DIR__ . '/../../api/pay-lib.php';

$fails = 0;
function check(string $name, bool $ok): void
{
    global $fails;
    echo ($ok ? 'ok   ' : 'FAIL ') . $name . "\n";
    $fails += $ok ? 0 : 1;
}

$cfg = ['mono_token' => 't', 'wfp_merchant' => 'm', 'wfp_secret' => 's'];
$ref = 'ff-20261226-120000-abc123';
$ask = function (array $row, int $code, $body, string $err = '') use ($cfg, $ref, &$sent): string {
    return order_status($cfg, $ref, $row, function (...$a) use ($code, $body, $err, &$sent) {
        $sent = $a;
        return [$code, is_string($body) ? $body : json_encode($body), $err];
    });
};
$mono = ['provider' => 'mono', 'invoice' => 'inv1'];
$wfp  = ['provider' => 'wfp', 'invoice' => ''];

foreach (['success' => 'paid', 'processing' => 'wait', 'hold' => 'wait', 'created' => 'none',
          'failure' => 'none', 'reversed' => 'none', 'expired' => 'none', 'new-one' => 'none'] as $st => $want) {
    check("mono $st → $want", $ask($mono, 200, ['invoiceId' => 'inv1', 'status' => $st]) === $want);
}
check('mono: запит GET зі своїм токеном', $sent[0] === 'GET' && str_ends_with($sent[1], 'invoiceId=inv1') && $sent[3] === ['X-Token: t']);
check('mono: чужий рахунок у відповіді → error', $ask($mono, 200, ['invoiceId' => 'x', 'status' => 'success']) === 'error-200');
check('mono: без номера рахунку → error', $ask(['provider' => 'mono', 'invoice' => ''], 200, ['status' => 'success']) === 'error-config');

foreach (['Approved' => 'paid', 'InProcessing' => 'wait', 'Pending' => 'wait', 'WaitingAuthComplete' => 'wait',
          'Declined' => 'none', 'Expired' => 'none', 'Refunded' => 'none', 'Voided' => 'none', 'Created' => 'none'] as $st => $want) {
    check("wfp '$st' → $want", $ask($wfp, 200, ['orderReference' => $ref, 'transactionStatus' => $st]) === $want);
}
$q = json_decode($sent[2], true);
check('wfp: підпис запиту — merchant;order', $q['transactionType'] === 'CHECK_STATUS'
    && $q['merchantSignature'] === hash_hmac('md5', "m;$ref", 's'));
check('wfp: чужий рахунок → error', $ask($wfp, 200, ['orderReference' => 'x', 'transactionStatus' => 'Approved']) === 'error-200');
check('wfp: відмова з кодом → error-код', $ask($wfp, 200, ['reason' => 'Invalid signature', 'reasonCode' => 1113]) === 'error-1113');
check('шлюз мовчить → error', $ask($wfp, 0, '', 'timeout') === 'error-0' && $ask($mono, 500, 'oops') === 'error-500');
check('немає ключів → error', order_status([], $ref, $wfp, fn () => [200, '{}', '']) === 'error-config');

check('успіх лише на paid', return_page('paid', false) === '/oplata-uspih.html'
    && return_page('wait', false) === '/oplata-ne-pidtverdzheno.html'
    && return_page('none', true) === '/oplata-ne-pidtverdzheno.html?lang=ru'
    && return_page('error-1113', true) === '/oplata-ne-pidtverdzheno.html?lang=ru&check=1113'
    && return_page('error-0', false) === '/oplata-ne-pidtverdzheno.html?check=0');
check('номер рахунку перевіряється', order_load('../../etc/passwd') === null && order_load('') === null);
check('обидві сторінки існують', is_file(__DIR__ . '/../../oplata-uspih.html') && is_file(__DIR__ . '/../../oplata-ne-pidtverdzheno.html'));

echo $fails === 0 ? "усе гаразд\n" : "помилок: $fails\n";
exit($fails === 0 ? 0 : 1);
