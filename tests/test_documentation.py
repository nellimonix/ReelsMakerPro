import re
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = (
    'README.md',
    'README_RU.md',
    'instruction.md',
    'instruction_RU.md',
    'CONTRIBUTING.md',
    'SECURITY.md',
    'SUPPORT.md',
    'CODE_OF_CONDUCT.md',
)
MARKDOWN_LINK_PATTERN = re.compile(r'\[[^]]+\]\((?!https?://|#)([^)#]+)(?:#[^)]*)?\)')


class DocumentationTests(unittest.TestCase):
    def test_language_switches(self):
        expected_links = {
            'README.md': ('README_RU.md', 'instruction.md'),
            'README_RU.md': ('README.md', 'instruction_RU.md'),
            'instruction.md': ('instruction_RU.md',),
            'instruction_RU.md': ('instruction.md',),
        }

        for document, links in expected_links.items():
            content = (PROJECT_ROOT / document).read_text(encoding='utf-8')
            for link in links:
                with self.subTest(document=document, link=link):
                    self.assertIn(link, content)

    def test_relative_markdown_links_exist(self):
        for document in DOCUMENTS:
            document_path = PROJECT_ROOT / document
            content = document_path.read_text(encoding='utf-8')
            for target in MARKDOWN_LINK_PATTERN.findall(content):
                target_path = (document_path.parent / target).resolve()
                with self.subTest(document=document, target=target):
                    self.assertTrue(target_path.exists(), f'Missing link target: {target}')


if __name__ == '__main__':
    unittest.main()
