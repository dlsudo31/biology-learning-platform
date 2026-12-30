import json, re, collections

subjects = {
    "subj_foundations":"A","subj_cell_bio":"B","subj_biochemistry":"C","subj_mol_bio":"D",
    "subj_genetics":"E","subj_microbiology":"F","subj_immunology":"G","subj_physiology":"H",
    "subj_dev_bio":"I","subj_evo_eco":"J","subj_struct_bio":"K","subj_bioinformatics":"L",
    "subj_exp_bio":"M"
}

with open("chapters-raw.json") as f:
    chapters = json.load(f)

errors = []
warnings = []

# 1. JSON parsed OK (if we got here)
print(f"[OK] JSON 문법 유효. chapter 수 = {len(chapters)}")

# 2. duplicate id / curriculum_code
ids = [c["id"] for c in chapters]
codes = [c["curriculum_code"] for c in chapters]
dup_ids = [k for k,v in collections.Counter(ids).items() if v>1]
dup_codes = [k for k,v in collections.Counter(codes).items() if v>1]
if dup_ids: errors.append(f"중복 id: {dup_ids}")
if dup_codes: errors.append(f"중복 curriculum_code: {dup_codes}")

# 3. subject_id references valid
for c in chapters:
    if c["subject_id"] not in subjects:
        errors.append(f"{c['curriculum_code']}: 알 수 없는 subject_id {c['subject_id']}")

# 4. curriculum_code prefix matches subject
for c in chapters:
    prefix = c["curriculum_code"].split("-")[0]
    if subjects.get(c["subject_id"]) != prefix:
        errors.append(f"{c['id']}: code 접두사 {prefix} != subject 문자 {subjects.get(c['subject_id'])}")

# 5. per-subject order_index contiguous 1..n and code number matches order
by_subj = collections.defaultdict(list)
for c in chapters:
    by_subj[c["subject_id"]].append(c)
for sid, cs in by_subj.items():
    cs_sorted = sorted(cs, key=lambda x: x["order_index"])
    for i, c in enumerate(cs_sorted, start=1):
        if c["order_index"] != i:
            errors.append(f"{sid}: order_index 불연속 at {c['curriculum_code']} (기대 {i})")
        codenum = int(c["curriculum_code"].split("-")[1])
        if codenum != c["order_index"]:
            warnings.append(f"{c['curriculum_code']}: code 번호 != order_index {c['order_index']}")

# 6. level range 1..4
for c in chapters:
    if c["level"] not in (1,2,3,4):
        errors.append(f"{c['curriculum_code']}: level 범위 벗어남 {c['level']}")

# 7. chapter counts vs Gemini's claimed table
claimed = {"A":6,"B":10,"C":10,"D":9,"E":9,"F":8,"G":9,"H":8,"I":8,"J":8,"K":7,"L":8,"M":11}
actual = collections.Counter(c["curriculum_code"].split("-")[0] for c in chapters)
for k in claimed:
    if claimed[k] != actual.get(k,0):
        errors.append(f"분야 {k}: 선언한 대단원 수 {claimed[k]} != 실제 {actual.get(k,0)}")
print(f"[OK] 선언 총합 {sum(claimed.values())}, 실제 {len(chapters)}")

print("\n=== 분야별 대단원 수 ===")
for k in "ABCDEFGHIJKLM":
    print(f"  {k}: {actual.get(k,0)}")

print("\n=== ERRORS ===")
print("없음" if not errors else "\n".join(errors))
print("\n=== WARNINGS ===")
print("없음" if not warnings else "\n".join(warnings))
