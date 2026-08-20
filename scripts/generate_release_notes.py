import argparse
import collections
import datetime
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path


SEMVER_PATTERN = re.compile(r'^v?\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$')
CONVENTIONAL_PATTERN = re.compile(
    r'^(?P<type>[a-z]+)(?:\([^)]*\))?(?P<breaking>!)?:\s*(?P<description>.+)$',
    re.IGNORECASE,
)
NOREPLY_PATTERN = re.compile(r'^(?:\d+\+)?(?P<login>[^@+]+)@users\.noreply\.github\.com$', re.IGNORECASE)
CATEGORIES = {
    'feat': '✨ Новые возможности',
    'fix': '🐛 Исправления',
    'perf': '⚡ Производительность',
    'refactor': '♻️ Рефакторинг',
    'docs': '📝 Документация',
    'test': '✅ Тесты',
    'build': '🏗️ Сборка и зависимости',
    'ci': '🏗️ Сборка и зависимости',
    'chore': '🧰 Обслуживание',
}
MAX_COMMIT_ROWS = 100


@dataclass(frozen=True)
class Commit:
    full_hash: str
    short_hash: str
    date: str
    author_name: str
    author_email: str
    subject: str


def run_git(*arguments: str, check: bool = True) -> str:
    result = subprocess.run(
        ['git', *arguments],
        check=False,
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace',
    )
    if check and result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or 'git command failed')
    return result.stdout.strip()


def previous_tag(tag: str) -> str | None:
    result = run_git('describe', '--tags', '--abbrev=0', f'{tag}^', check=False)
    return result or None


def load_commits(revision_range: str) -> list[Commit]:
    output = run_git(
        'log',
        '--reverse',
        '--date=short',
        '--format=%H%x1f%h%x1f%ad%x1f%aN%x1f%aE%x1f%s%x1e',
        revision_range,
    )
    commits = []
    for record in output.split('\x1e'):
        fields = record.strip().split('\x1f')
        if len(fields) != 6:
            continue
        commits.append(Commit(*fields))
    return commits


def escape_markdown(value: str) -> str:
    return value.replace('|', '\\|').replace('\r', ' ').replace('\n', ' ').strip()


def contributor_label(name: str, email: str) -> str:
    match = NOREPLY_PATTERN.match(email)
    if match:
        login = match.group('login')
        return f'[@{escape_markdown(login)}](https://github.com/{login})'
    return escape_markdown(name)


def category_for(subject: str) -> str:
    match = CONVENTIONAL_PATTERN.match(subject)
    if not match:
        return '📦 Прочие изменения'
    if match.group('breaking'):
        return '💥 Критические изменения'
    return CATEGORIES.get(match.group('type').lower(), '📦 Прочие изменения')


def asset_rows(repository_url: str, tag: str, version: str) -> list[tuple[str, str]]:
    base_url = f'{repository_url}/releases/download/{tag}'
    assets = [
        (f'ReelsMakerPro-{version}_packed.exe', 'Релизная версия со встроенными FFmpeg, FFprobe и yt-dlp.'),
        (f'ReelsMakerPro-{version}_external.exe', 'Релизная версия для внешних FFmpeg и yt-dlp.'),
        (f'ReelsMakerPro-{version}_debug_packed.exe', 'Отладочная версия со встроенными инструментами и консолью.'),
        (f'ReelsMakerPro-{version}_debug_external.exe', 'Отладочная версия с консолью для внешних инструментов.'),
    ]
    return [(f'[{name}]({base_url}/{name})', description) for name, description in assets]


def make_notes(tag: str, repository: str) -> str:
    if not SEMVER_PATTERN.fullmatch(tag):
        raise ValueError(f'Unsupported release tag: {tag}')

    run_git('rev-parse', '--verify', f'{tag}^{{commit}}')
    version = tag[1:] if tag.startswith('v') else tag
    repository_url = f'https://github.com/{repository}'
    old_tag = previous_tag(tag)
    revision_range = f'{old_tag}..{tag}' if old_tag else tag
    commits = load_commits(revision_range)
    if not commits:
        raise RuntimeError(f'No commits found for {revision_range}')

    contributor_counts = collections.Counter(commit.author_email.casefold() for commit in commits)
    contributor_names = {}
    for commit in commits:
        contributor_names[commit.author_email.casefold()] = (commit.author_name, commit.author_email)

    previous_emails = set()
    if old_tag:
        previous_emails = {
            email.casefold()
            for email in run_git('log', '--format=%aE', old_tag).splitlines()
            if email.strip()
        }
    new_emails = set(contributor_counts) - previous_emails
    category_counts = collections.Counter(category_for(commit.subject) for commit in commits)
    tag_date = run_git('show', '-s', '--format=%cI', f'{tag}^{{commit}}')[:10]
    generated_date = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

    if old_tag:
        comparison = f'[{old_tag}...{tag}]({repository_url}/compare/{old_tag}...{tag})'
    else:
        comparison = f'[{tag}]({repository_url}/tree/{tag})'

    lines = [
        f'# ReelsMakerPro {version}',
        '',
        '| Параметр | Значение |',
        '|---|---|',
        f'| Тег | `{tag}` |',
        f'| Дата релиза | {tag_date} |',
        f'| Коммитов | {len(commits)} |',
        f'| Контрибьюторов | {len(contributor_counts)} |',
        f'| Новых контрибьюторов | {len(new_emails)} |',
        f'| Сравнение | {comparison} |',
        '',
        '## Изменения',
        '',
        '| Категория | Количество |',
        '|---|---:|',
    ]

    category_order = [
        '💥 Критические изменения',
        *CATEGORIES.values(),
        '📦 Прочие изменения',
    ]
    for category in dict.fromkeys(category_order):
        if category_counts[category]:
            lines.append(f'| {category} | {category_counts[category]} |')

    lines.extend([
        '',
        '## Коммиты',
        '',
        '| Дата | Коммит | Описание | Автор |',
        '|---|---|---|---|',
    ])
    visible_commits = list(reversed(commits[-MAX_COMMIT_ROWS:]))
    for commit in visible_commits:
        commit_url = f'{repository_url}/commit/{commit.full_hash}'
        author = contributor_label(commit.author_name, commit.author_email)
        lines.append(
            f'| {commit.date} | [`{commit.short_hash}`]({commit_url}) | '
            f'{escape_markdown(commit.subject)} | {author} |'
        )
    hidden_commit_count = len(commits) - len(visible_commits)
    if hidden_commit_count:
        lines.extend(['', f'Ещё {hidden_commit_count} коммитов доступны по ссылке сравнения.'])

    lines.extend([
        '',
        '## Контрибьюторы',
        '',
        '| Контрибьютор | Коммитов | Статус |',
        '|---|---:|---|',
    ])
    sorted_contributors = sorted(
        contributor_counts.items(),
        key=lambda item: (-item[1], contributor_names[item[0]][0].casefold()),
    )
    for email_key, count in sorted_contributors:
        name, email = contributor_names[email_key]
        status = 'Новый' if email_key in new_emails else 'Участник проекта'
        lines.append(f'| {contributor_label(name, email)} | {count} | {status} |')

    lines.extend(['', '## Новые контрибьюторы', ''])
    if new_emails:
        for email_key in sorted(new_emails, key=lambda key: contributor_names[key][0].casefold()):
            name, email = contributor_names[email_key]
            lines.append(f'- {contributor_label(name, email)}')
    else:
        lines.append('В этом релизе новых контрибьюторов нет.')

    lines.extend([
        '',
        '## Файлы релиза',
        '',
        '| Файл | Описание |',
        '|---|---|',
    ])
    for asset, description in asset_rows(repository_url, tag, version):
        lines.append(f'| {asset} | {description} |')

    lines.extend([
        '',
        f'Полная история: {comparison}',
        '',
        f'_Описание сформировано автоматически {generated_date}._',
        '',
    ])
    return '\n'.join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--tag', required=True)
    parser.add_argument('--repository', required=True)
    parser.add_argument('--output', required=True, type=Path)
    arguments = parser.parse_args()

    notes = make_notes(arguments.tag, arguments.repository)
    arguments.output.write_text(notes, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
