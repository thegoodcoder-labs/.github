import unittest
from catalog import START, END, projects, update


class Catalog(unittest.TestCase):
    def test_filter_and_pages(self):
        row = dict(name='tgc-demo', owner={'login': 'thegoodcoder-labs'}, visibility='public',
                   private=False, fork=False, archived=False, disabled=False, size=1,
                   topics=['thegoodcoder-labs'], license={'spdx_id': 'MIT'})
        invalid = [dict(private=True), dict(visibility='internal'), dict(fork=True),
                   dict(archived=True), dict(disabled=True), dict(size=0), dict(name='.github'),
                   dict(name='tgc-](url)'), dict(topics=[]), dict(license=None),
                   dict(license={'spdx_id': 'NOASSERTION'}), dict(owner={'login': 'other'})]
        for change in invalid:
            self.assertEqual(projects(lambda page: [dict(row, **change)]), [])
        pages = [[row] * 100, [dict(row, name='tgc-api')]]
        self.assertEqual(projects(lambda page: pages[page-1]), ['tgc-api', 'tgc-demo'])
        with self.assertRaises(ValueError):
            projects(lambda page: {})

    def test_update(self):
        for pt in (True, False):
            initial = 'prefix' + START + END + 'suffix'
            result = update(initial, ['tgc-api'], pt)
            self.assertEqual(result, update(result, ['tgc-api'], pt))
            self.assertNotIn('tgc-api', update(result, [], pt))
            self.assertTrue(result.startswith('prefix') and result.endswith('suffix'))
        with self.assertRaises(ValueError):
            update('no markers', [], False)