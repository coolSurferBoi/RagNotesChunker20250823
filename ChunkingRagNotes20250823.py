import re
import pandas as pd

# Read your markdown file
with open("RagNotes20250823.md", "r", encoding="utf-8") as f:
    markdown_text = f.read()

def contains_strict_hash(s: str, n :int) -> bool:
    hash_part = '#'*n
    pattern = rf"^{hash_part}(?!#)"
    return bool(re.match(pattern, s))

sections = []
subsections = []
topics = []
datas = []

def addData(sectionData,subsectionData,topicData,dataData):
    sections.append(sectionData)
    subsections.append(subsectionData)
    topics.append(topicData)
    datas.append(dataData)

section = None
subsection = None
topic = None
data = None

lines = markdown_text.split("\n")
for line in lines:
    sline = line.strip()
    if sline:
        # Set Section
        if contains_strict_hash(sline,2):
            if section:
                addData(section,subsection,topic,data)
                subsection = None
                topic = None
                data = None
            section = sline.split(r'##')[1]
        # Set Subsection
        elif contains_strict_hash(sline,3):
            if subsection:
                addData(section,subsection,topic,data)
                topic = None
                data = None
            subsection = sline.split(r'###')[1]
        # Set topic
        elif contains_strict_hash(sline,4):
            if topic:
                addData(section,subsection,topic,data)
                data = None
            topic = sline.split(r'####')[1]
        else:
            if data:
                data += sline
            else:
                data = sline

df = pd.DataFrame({
    "Section": sections,
    "Subsection": subsections,
    "Topic": topics,
    "Data": datas
})

name = f"RAGNotesChunked_{pd.Timestamp.today().strftime("%Y%m%d")}"
df.to_excel(f'{name}.xlsx',index=False)