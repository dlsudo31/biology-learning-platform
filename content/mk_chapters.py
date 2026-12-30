import re, json
# web/data/curriculum.ts 에서 chapters 배열 파싱
txt=open("/projects/sandbox/web/data/curriculum.ts",encoding="utf-8").read()
# chapter_focus 는 Gemini v4 part2/3 원문에 있으나 web엔 없음 -> focus 맵 별도 지정
focus=json.load(open("chapter_focus.json")) if __import__("os").path.exists("chapter_focus.json") else {}
# web chapters 추출
m=re.search(r"export const chapters: Chapter\[\] = \[(.*?)\n\];", txt, re.S)
body=m.group(1)
objs=re.findall(r"\{[^{}]*\}", body)
chapters=[]
for o in objs:
    d={}
    for key in ["id","curriculum_code","subject_id","title_ko","title_en"]:
        mm=re.search(key+r':\s*"([^"]*)"', o); d[key]=mm.group(1)
    d["level"]=int(re.search(r"level:\s*(\d)",o).group(1))
    d["order_index"]=int(re.search(r"order_index:\s*(\d+)",o).group(1))
    d["parent_id"]=None
    d["chapter_focus"]=focus.get(d["id"],"")
    chapters.append({"id":d["id"],"curriculum_code":d["curriculum_code"],"subject_id":d["subject_id"],"parent_id":None,"title_ko":d["title_ko"],"title_en":d["title_en"],"level":d["level"],"order_index":d["order_index"],"chapter_focus":d["chapter_focus"]})
json.dump(chapters, open("chapters_v5.json","w",encoding="utf-8"), ensure_ascii=False)
print("chapters:", len(chapters), "| focus 채워진 수:", sum(1 for c in chapters if c["chapter_focus"]))
