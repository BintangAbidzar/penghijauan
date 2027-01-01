from bisect import bisect_left
from datetime import date
from pathlib import Path
from statistics import median
import csv
import math
import random
import re
import subprocess
import sys

PROGRAMS = {"C": "./bench-c", "C++": "./bench-cpp", "Rust": "./bench-rust"}
SOURCES = {"C": "main.c", "C++": "main.cpp", "Rust": "main.rs"}
COMPILERS = {
    "C": ["gcc", "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror"],
    "C++": ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror"],
    "Rust": ["rustc", "--edition=2021", "-C", "opt-level=3", "-D", "warnings"],
}
ALGORITHMS = ["Quick Sort", "Merge Sort", "Binary Search"]
HISTORY = Path("history.csv")
FIELDS = ["date", "language", "quick_ms", "merge_ms", "search_ms"]
SCENARIOS = ["random", "ascending", "descending", "duplicates", "nearly-sorted",
             "equal", "alternating", "wide-range", "hits", "misses",
             "sorted-blocks", "negative"]


def dataset(values, keys):
    data = [len(values), len(keys), *values, *keys]
    ordered = sorted(values)
    positions = [bisect_left(ordered, key) for key in keys]
    return " ".join(map(str, data)), [ordered, ordered, positions]


def measure(language, case):
    data, expected = case
    output = subprocess.check_output(
        [PROGRAMS[language]], input=data, text=True, timeout=20
    ).splitlines()
    if len(output) != 4:
        raise ValueError(f"{language}: invalid output")
    for algorithm, line, reference in zip(ALGORITHMS, output[1:], expected):
        if list(map(int, line.split())) != reference:
            raise ValueError(f"{language}: incorrect {algorithm} result")
    times = list(map(float, output[0].split()))
    if len(times) != 3 or not all(math.isfinite(t) and t >= 0 for t in times):
        raise ValueError(f"{language}: invalid timing")
    return times


def test_algorithms():
    cases = [[], [1], [3] * 32, list(range(101)), list(range(100, -1, -1)),
             [2**31 - 1, -3, 2, -3, 0, -(2**31)]]
    for values in cases:
        case = dataset(values, [-(2**31), -3, 0, 1, 2, 3, 4, 2**31 - 1])
        for language in PROGRAMS:
            measure(language, case)
    print("Edge cases passed", flush=True)


def scenario_data(name):
    rng = random.Random(42)
    values = [rng.randrange(-50000, 50000) for _ in range(50000)]
    keys = [rng.randrange(-60000, 60000) for _ in range(50000)]
    if name == "ascending":
        values.sort()
    elif name == "descending":
        values.sort(reverse=True)
    elif name == "duplicates":
        values = [rng.randrange(32) for _ in values]
        keys = [rng.randrange(-8, 40) for _ in keys]
    elif name == "nearly-sorted":
        values.sort()
        for _ in range(500):
            i, j = rng.sample(range(len(values)), 2)
            values[i], values[j] = values[j], values[i]
    elif name == "equal":
        values = [0] * len(values)
        keys = [rng.randrange(-1, 2) for _ in keys]
    elif name == "alternating":
        values = [v for i in range(25000) for v in (-i, i)]
    elif name == "wide-range":
        values = [rng.randrange(-2**31, 2**31) for _ in values]
        keys = [rng.randrange(-2**31, 2**31) for _ in keys]
    elif name == "hits":
        keys = rng.choices(values, k=len(keys))
    elif name == "misses":
        values = [2 * value for value in values]
        keys = [2 * key + 1 for key in keys]
    elif name == "sorted-blocks":
        for start in range(0, len(values), 500):
            values[start:start + 500] = sorted(values[start:start + 500])
    elif name == "negative":
        values = [rng.randrange(-100000, 0) for _ in values]
        keys = [rng.randrange(-120000, 0) for _ in keys]
    elif name != "random":
        raise ValueError(name)
    return dataset(values, keys)


def benchmark(case):
    samples = {language: [] for language in PROGRAMS}
    order = list(PROGRAMS)
    for trial in range(8):
        for language in order:
            times = measure(language, case)
            if trial:
                samples[language].append(times)
        order = order[1:] + order[:1]
    return {lang: [f"{median(col):.6f}" for col in zip(*runs)]
            for lang, runs in samples.items()}


def draw_chart(rows):
    days = sorted({row[0] for row in rows})[-30:]
    colors = ["#58d7af", "#86b9ff", "#ffae72"]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="330" viewBox="0 0 960 330">',
           '<rect width="960" height="330" rx="14" fill="#101a29"/>',
           '<g font-family="sans-serif" font-size="15" fill="#e5effa">',
           f'<text x="24" y="34">Median (ms) · {days[0]} — {days[-1]}</text>']
    for i, (lang, color) in enumerate(zip(PROGRAMS, colors)):
        svg.append(f'<text x="{715+i*80}" y="34" fill="{color}">● {lang}</text>')
    for i, title in enumerate(ALGORITHMS):
        x = 62 + i * 316
        values = {(r[0], r[1]): float(r[i+2]) for r in rows if r[0] in days}
        scale = max(1, math.ceil(max(values.values()) * 1.1))
        svg.append(f'<text x="{x}" y="80" font-weight="bold">{title}</text>')
        for tick in range(3):
            y = 278 - tick * 85
            svg.append(f'<path d="M{x} {y}h235" stroke="#344359"/>')
            svg.append(f'<text x="{x-9}" y="{y+5}" text-anchor="end">{scale*tick/2:g}</text>')
        for lang, color in zip(PROGRAMS, colors):
            points = []
            for j, day in enumerate(days):
                px = x + (117 if len(days) == 1 else j * 235 / (len(days)-1))
                py = 278 - 170 * values[day, lang] / scale
                points.append(f"{px:.1f},{py:.1f}")
                svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{color}"/>')
            if len(points) > 1:
                line = " ".join(points)
                svg.append(f'<polyline points="{line}" stroke="{color}" fill="none" stroke-width="2"/>')
        for j in sorted({0, len(days)-1}):
            px = x + (117 if len(days) == 1 else 235 if j else 0)
            svg.append(f'<text x="{px}" y="307" text-anchor="middle">{days[j][5:]}</text>')
    Path("trend.svg").write_text("\n".join(svg + ["</g></svg>"]) + "\n", encoding="utf-8")


def read_history(path):
    if not path.exists():
        return []
    with path.open(newline="") as source:
        reader = csv.reader(source)
        if next(reader) != FIELDS:
            raise ValueError(f"Unexpected CSV header: {path}")
        return list(reader)


def publish(day, results, rows, path):
    rows.extend([day, lang, *times] for lang, times in results.items())
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)
    if path != HISTORY:
        return
    draw_chart(rows)
    table = [f"### {day} · Median dalam milidetik", "",
             "| Algoritma | C | C++ | Rust |", "|:---|---:|---:|---:|"]
    for i, name in enumerate(ALGORITHMS):
        cells = [f"{float(result[i]):.3f}" for result in results.values()]
        table.append("| " + " | ".join([name, *cells]) + " |")
    table.extend(["", "![Tren waktu eksekusi hingga 30 hari pengukuran](trend.svg)",
                  "", "[Unduh riwayat lengkap](history.csv)"])
    readme = Path("README.md")
    before, rest = readme.read_text(encoding="utf-8").split("<!-- report -->")
    _, after = rest.split("<!-- /report -->")
    readme.write_text(before + "<!-- report -->\n" + "\n".join(table)
                      + "\n<!-- /report -->" + after, encoding="utf-8")


def history_path(name):
    if name not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {name}")
    return HISTORY if name == "random" else Path("results") / f"{name}.csv"


def compile_and_verify(expected=None):
    scenario = None
    for lang, program in PROGRAMS.items():
        subprocess.run([*COMPILERS[lang], SOURCES[lang], "-o", program], check=True)
        report = subprocess.check_output([program, "--report"], text=True, timeout=5)
        name, day, *fields = report.strip().split(",")
        if scenario is None:
            scenario = (name, day)
        if scenario != (name, day) or (expected and expected != scenario):
            raise ValueError(f"{lang}: inconsistent report date or scenario")
        if fields[0] != lang or [day, *fields] not in read_history(history_path(name)):
            raise ValueError(f"{lang}: --report differs from saved CSV")


def update_reports(name, day, results):
    for lang, filename in SOURCES.items():
        path = Path(filename)
        report = ",".join([name, day, lang, *results[lang]])
        # Match only the report declaration, never algorithm or CLI strings.
        source, count = re.subn(
            r'^(.*\b(?:report\[\]|report|REPORT: &str) = )"[^"]*";$',
            lambda match: f'{match[1]}"{report}";',
            path.read_text(encoding="utf-8"), flags=re.MULTILINE,
        )
        if count != 1:
            raise ValueError(f"{filename}: expected exactly one report declaration")
        path.write_text(source, encoding="utf-8")


def daily_plan(day):
    # Seeding by Jakarta date keeps retries consistent even before the first push.
    rng = random.Random(day)
    return ["random", *rng.sample(SCENARIOS[1:], rng.randint(3, 11))]


def run(day, save, commit):
    test_algorithms()
    plan = daily_plan(day) if save else SCENARIOS
    for name in plan:
        path = history_path(name)
        rows = read_history(path) if save else []
        if any(row[0] == day for row in rows):
            print(f"{day}: {name} already recorded")
            continue
        results = benchmark(scenario_data(name))
        print(name, results, flush=True)
        if save:
            publish(day, results, rows, path)
            update_reports(name, day, results)
            compile_and_verify((name, day))
        if commit:
            files = [str(path), *SOURCES.values()]
            if path == HISTORY:
                files.extend(["README.md", "trend.svg"])
            subprocess.run(["git", "add", "--", *files], check=True)
            message = f"Benchmark {name} · C, C++ dan Rust · {day}"
            subprocess.run(["git", "commit", "-m", message, "--", *files], check=True)


if __name__ == "__main__":
    compile_and_verify()
    commit = "--commit" in sys.argv
    run(date.today().isoformat(), "--publish" in sys.argv or commit, commit)
