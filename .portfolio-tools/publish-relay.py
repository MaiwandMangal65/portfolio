"""Pass one hidden terminal input to the Sites helper through a pipe."""
import msvcrt
import os
import subprocess
import sys

print('Ready for Site workflow JSON on stdin (input is hidden).', flush=True)
chars = []
while True:
    char = msvcrt.getwch()
    if char in ('\r', '\n'):
        break
    if char == '\x03':
        raise SystemExit(130)
    if char == '\x08':
        if chars:
            chars.pop()
    else:
        chars.append(char)
    if len(chars) > 65536:
        raise SystemExit('Workflow input too large.')
process = subprocess.Popen([
    r'C:/Users/Maiwand Mangal/AppData/Local/Programs/Microsoft VS Code/Code.exe',
    r'C:/Users/Maiwand Mangal/.codex/plugins/cache/openai-curated-remote/sites/1.1.7/scripts/site-workflow.mjs',
    '--project-id', 'appgprj_6b0d8d7ac7dc8191a383a0a4a76cd5b4'
], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
out, err = process.communicate((''.join(chars)+'\n').encode('utf-8'))
chars.clear()
sys.stdout.buffer.write(out)
sys.stderr.buffer.write(err)
raise SystemExit(process.returncode)
