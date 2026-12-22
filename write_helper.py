import os, sys, json, base64

def write_file(rel_path, content_b64):
    target = os.path.join(os.getcwd(), rel_path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    content = base64.b64decode(content_b64).decode('utf-8')
    with open(target, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Wrote: {rel_path} ({len(content)} chars)')

if __name__ == '__main__':
    if len(sys.argv) == 3:
        write_file(sys.argv[1], sys.argv[2])
