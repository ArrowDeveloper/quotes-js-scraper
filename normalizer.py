def Validate(parseddata):
    errorlist = []
    for value in parseddata:
        if value["author"] == None or value["author"] == "":
            errorlist.append({"item": value["author"], "Reason": "No Author"})
        if value["quote"] == None or value["quote"] == "":
            errorlist.append({"item": value["quote"], "Reason": "Empty Quotes"})
        if value["tags"] == None or not isinstance(value["tags"], list):
            errorlist.append({"item": value["tags"], "Reason": "Tags not found"})

    return errorlist

def Normalize(parseddata):
    normalizeddata = []
    for value in parseddata:
        normalizeddata.append({"author": value["author"] or "".strip(),
                               "quote": value["quote"] or "".strip().strip("\u201c\u201d"),
                               "tags": value["tags"]})
    return normalizeddata
        
        