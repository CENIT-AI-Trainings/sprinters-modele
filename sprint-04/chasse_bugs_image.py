import base64, json, urllib.request
def voir(chemin):
    image = open(chemin, "rb").read()
    corps = {"model": "moondream",
             "prompt": "Describe this image.",
             "image": [image], "stream": False}
    donnees = json.dumps(corps).encode("utf-8")
    requete = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate", donnees,
        {"Content-Type": "application/json"})
    reponse = json.load(urllib.request.urlopen(requete))
    return reponse["response"]

print(voir("image/gardien.jpg"))
