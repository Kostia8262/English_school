<?php
/**
 * Сюди WayForPay (POST) і MonoPay (GET) повертають людину після сторінки
 * оплати: і коли вона заплатила, і коли натиснула «Скасувати».
 *
 * До 26.12.2026 обидва шлюзи вели одразу на /oplata-uspih.html, і той, хто
 * скасував оплату, читав «Дякуємо, оплату отримано». Тепер сторінку обирає
 * відповідь самого шлюзу на запит про цей рахунок. Тому, що прийшло разом із
 * людиною, не віримо: таку адресу може відкрити хто завгодно.
 */

declare(strict_types=1);

require_once __DIR__ . '/pay-lib.php';

header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');

$ref    = is_string($_GET['order'] ?? null) ? $_GET['order'] : '';
$row    = order_load($ref);
$status = 'none';

if ($row !== null) {
    $cfg_path = private_dir() . '/pay-config.php';
    $cfg      = is_readable($cfg_path) ? require $cfg_path : null;
    if (is_array($cfg)) {
        // Банк інколи підтверджує на секунду-дві пізніше, ніж повертає людину.
        for ($try = 0; $try < 3; $try++) {
            if ($try > 0) {
                sleep(2);
            }
            $status = order_status($cfg, $ref, $row, 'http_call');
            if ($status !== 'wait') {
                break;
            }
        }
    } else {
        $status = 'error-config';
        log_problem('повернення з оплати: немає pay-config.php');
    }
}

// 303: WayForPay приходить POST-ом, а сторінку треба відкрити звичайним GET.
header('Location: ' . SITE_URL . return_page($status, ($row['lang'] ?? '') === 'ru'), true, 303);
