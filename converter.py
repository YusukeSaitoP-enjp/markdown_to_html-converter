import sys,markdown

def convert_md_to_html(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html = markdown.markdown(md_text)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print("変換完了！")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("使用方法: python converter.py input.md ouput.html")
        sys.exit(1)

    input_path=sys.argv[1]
    output_path=sys.argv[2]

    convert_md_to_html(input_path,output_path)