from pathlib import Path

output = Path('/output')
output.mkdir(exist_ok=True)
(output / 'entry.txt').write_text(
    'I got stuck behind a hearse and it felt rude to overtake.\n',
    encoding='utf-8',
)
