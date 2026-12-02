
import unittest
import json

import app as guestbook


class GuestbookTestCase(unittest.TestCase):

    def setUp(self):
        guestbook.REDIS_HOST = None
        guestbook.redis_client = None
        guestbook._memory_entries = []
        guestbook._memory_visits = 0

        self.client = guestbook.app.test_client()

    def test_index(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('DevOps 방명록'.encode(), response.data)

    def test_add_entry(self):
        response = self.client.post('/add', data={
            'name': '홍길동',
            'message': '테스트 메시지'
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(guestbook._memory_entries), 1)

    def test_api_entries(self):
        guestbook.add_entry('홍길동', '안녕하세요')

        response = self.client.get('/api/entries')

        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertEqual(data['count'], 1)
        self.assertEqual(data['entries'][0]['name'], '홍길동')

    def test_healthz(self):
        response = self.client.get('/healthz')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'ok')

    def test_readyz(self):
        response = self.client.get('/readyz')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'ready')


if __name__ == '__main__':
    unittest.main()

