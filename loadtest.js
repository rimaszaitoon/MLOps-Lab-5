import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 20 },
    { duration: '2m', target: 60 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],
  },
};

export default function () {
  const url = 'http://host.docker.internal:8081/predict';

  const payload = JSON.stringify({
    tenure_months: 12,
    monthly_charges: 70,
    support_calls: 1,
    contract: 'month-to-month',
    internet_service: 'fiber',
  });

  const params = {
    headers: {
      'Content-Type': 'application/json',
      Host: 'churn.local',
    },
  };

  const response = http.post(url, payload, params);

  check(response, {
    'status is 200': (r) => r.status === 200,
    'response has churn_probability': (r) =>
      r.json('churn_probability') !== undefined,
  });

  sleep(1);
}

