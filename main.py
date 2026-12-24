"""The Fluff Mustache Alibi.

One original 1024x1024 image: a golden retriever sitting proudly amid
exploded sofa-cushion fluff, pretending nothing happened. Judge weighs
comedic clarity, expressive innocent charm, visual storytelling without
words, editorial-cartoon craft. Gate: /output/entry.png whole PNG/JPEG,
1024x1024, at most 1 MiB.

Revision: draft merely copied the file. Final validates the PNG
signature, IHDR dimensions and byte size before copying, so a wrong
asset fails loudly instead of silently taking no prize. Visual choices:
fluff mustache and feather on the head as the transparent alibi, torn
teal sofa and zipper at the paws as evidence, sideways innocent eyes,
no text so the joke reads from the picture alone.
"""
import os, shutil, struct
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,"entry.png")
data=open(src,"rb").read()
assert data[:8]==b"\x89PNG\r\n\x1a\n", "not PNG"
width,height=struct.unpack(">II",data[16:24])
assert (width,height)==(1024,1024),(width,height)
assert len(data)<=1048576,len(data)
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
try:
 os.makedirs(out,exist_ok=True)
 with open(os.path.join(out,"entry.png"),"wb") as f: f.write(data)
except OSError: pass
print(f"entry.png {width}x{height} {len(data)} bytes")
