
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
    vus: 5,
    duration: '30s',
};

export default function () {
    const url = 'http://127.0.0.1:54033/api/scan/';

    const payload = JSON.stringify({
        url: 'example.com'
    });

    const params = {
        headers: {
            'Content-Type': 'application/json',
        },
    };

    const response = http.post(url, payload, params);

    check(response, {
        'status berhasil (2xx)': (r) => r.status >= 200 && r.status < 300,
    });

    sleep(1);
}
