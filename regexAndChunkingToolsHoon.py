class regexAndChunkingToolsHoon:

    def __init__(self):
        self.sections = []
        self.subsections = []
        self.topics = []
        self.content = []
    
    def addData(self,sectionData,subsectionData,topicData,dataData):
        self.sections.append(sectionData or "")
        self.subsections.append(subsectionData or "")
        self.topics.append(topicData or "")
        self.content.append(dataData or "")

    def parse_markdown_blocks(self,markdown_text):
        block = {"section": None, "subsection": None, "topic": None, "content": []}

        for line in markdown_text.splitlines():
            sline = line.strip()
            if not line:
                continue

            if sline.startswith("## "):
                if block["section"] or block["content"]:
                    yield {**block, "content": "\n".join(block["content"]) or None}
                block = {"section": sline.lstrip("#").strip(), "subsection": None, "topic": None, "content": []}

            elif sline.startswith("### "):
                if block["subsection"] or block["content"]:
                    yield {**block, "content": "\n".join(block["content"]) or None}
                block = {"section": block["section"], "subsection": sline.lstrip("#").strip(), "topic": None, "content": []}

            elif sline.startswith("#### "):
                if block["topic"] or block["content"]:
                    yield {**block, "content": "\n".join(block["content"]) or None}
                block = {"section": block["section"], "subsection": block["subsection"], "topic": sline.lstrip("#").strip(), "content": []}

            else:
                block["content"].append(sline)

        # flush last
        if block["section"] or block["subsection"] or block["topic"] or block["content"]:
            yield {**block, "content": "\n".join(block["content"]) or None}


    def getSections(self):
        return self.sections
    
    def getSubsections(self):
        return self.subsections
    
    def getTopics(self):
        return self.topics
    
    def getContent(self):
        return self.content