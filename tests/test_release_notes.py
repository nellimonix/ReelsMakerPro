import unittest
from unittest.mock import patch

from scripts.generate_release_notes import (
    Commit,
    asset_rows,
    category_for,
    contributor_label,
    make_notes,
)


class ReleaseNotesTests(unittest.TestCase):
    def test_category_for_conventional_commits(self):
        self.assertEqual(category_for('feat(ui): add preview'), '✨ Новые возможности')
        self.assertEqual(category_for('fix!: change output format'), '💥 Критические изменения')
        self.assertEqual(category_for('Update documentation'), '📦 Прочие изменения')

    def test_contributor_label_uses_github_login(self):
        label = contributor_label('Contributor', '123+octocat@users.noreply.github.com')
        self.assertEqual(label, '[@octocat](https://github.com/octocat)')

    def test_asset_rows_include_every_build_variant(self):
        rows = asset_rows('https://github.com/example/project', 'v1.2.3', '1.2.3')
        names = '\n'.join(name for name, _ in rows)

        self.assertEqual(len(rows), 4)
        self.assertIn('ReelsMakerPro-1.2.3_packed.exe', names)
        self.assertIn('ReelsMakerPro-1.2.3_external.exe', names)
        self.assertIn('ReelsMakerPro-1.2.3_debug_packed.exe', names)
        self.assertIn('ReelsMakerPro-1.2.3_debug_external.exe', names)

    @patch('scripts.generate_release_notes.previous_tag', return_value='1.2.2')
    @patch('scripts.generate_release_notes.load_commits')
    @patch('scripts.generate_release_notes.run_git')
    def test_make_notes_renders_release_summary(self, run_git, load_commits, previous_tag):
        run_git.side_effect = ['', '', '2026-08-23T12:00:00+00:00']
        load_commits.return_value = [
            Commit(
                full_hash='a' * 40,
                short_hash='aaaaaaa',
                date='2026-08-23',
                author_name='Octocat',
                author_email='octocat@users.noreply.github.com',
                subject='docs(readme): improve setup guide',
            )
        ]

        notes = make_notes('1.2.3', 'example/project')

        self.assertIn('# ReelsMakerPro 1.2.3', notes)
        self.assertIn('| 📝 Документация | 1 |', notes)
        self.assertIn('1.2.2...1.2.3', notes)
        self.assertIn('[@octocat](https://github.com/octocat)', notes)
        previous_tag.assert_called_once_with('1.2.3')


if __name__ == '__main__':
    unittest.main()
