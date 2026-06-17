import subprocess, sys, os

def convert(md_path, docx_path, reference='reference.docx'):
    cmd = ['pandoc', md_path, '-o', docx_path, '--from', 'markdown+raw_html', '--to', 'docx', '--wrap', 'none', '--standalone']
    if os.path.exists(reference):
        cmd += ['--reference-doc', reference]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(1)

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('usage: python convert.py input.md output.docx')
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])