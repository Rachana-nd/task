
import os
import sys
import json
import tempfile
import unicodedata


def clean_name(name):
    name = "".join(
        char for char in name
        if char not in "/\\" and unicodedata.category(char) != "Cc"
    )
    name = name.strip()

    if not name:
        name = "Untitled.txt"

    return name


def limit_name_length(name):
    if len(name) <= 100:
        return name

    dot = name.rfind(".")

    if dot > 0:
        base = name[:dot]
        ext = name[dot:]
    else:
        base = name
        ext = ""

    base = base[:max(0, 100 - len(ext))].rstrip()
    return base + ext


def split_name(name):
    dot = name.rfind(".")

    if dot > 0:
        return name[:dot], name[dot:]

    return name, ""


def safe_write(folder, filename, content):
    final_path = os.path.join(folder, filename)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=folder,
            delete=False
        ) as temp:
            temp.write(content)
            temp_path = temp.name

        os.replace(temp_path, final_path)

    except Exception:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        raise

    return final_path


def place_note(folder, name, content):
    os.makedirs(folder, exist_ok=True)

    name = limit_name_length(clean_name(name))
    base, ext = split_name(name)

    existing = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        if os.path.isfile(path):
            existing[filename.casefold()] = path

    number = 0

    while True:
        if number == 0:
            candidate = name
        else:
            candidate = f"{base} ({number}){ext}"

        key = candidate.casefold()

        if key not in existing:
            action = "created" if number == 0 else "renamed"
            final_path = safe_write(folder, candidate, content)
            return final_path, action

        existing_path = existing[key]

        with open(existing_path, "rb") as file:
            if file.read() == content:
                return existing_path, "reused"

        number += 1


def main():
    if len(sys.argv) != 3:
        print("Usage: python place_notes.py downloads.json <folder>")
        sys.exit(1)

    json_file = sys.argv[1]
    folder = sys.argv[2]

    os.makedirs(folder, exist_ok=True)

    with open(json_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    for item in data["existing_files"]:
        path = os.path.join(folder, item["name"])
        with open(path, "wb") as file:
            file.write(item["content"].encode("utf-8"))

    results = []

    for item in data["downloads"]:
        content = item["content"].encode("utf-8")

        final_path, action = place_note(
            folder,
            item["name"],
            content
        )

        results.append({
            "id": item["id"],
            "file": os.path.basename(final_path),
            "action": action
        })

    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
