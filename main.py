"""Write the rain-on-laundry entry image to the output directory.

One wordless frame: fresh laundry on the line under a single dark
cloud, the first fat raindrop splashing the towel, sun still shining
on the other half of the yard, and the owner sprinting in with the
empty basket, face frozen in betrayal.
"""
import os
import pathlib
import shutil

here = pathlib.Path(__file__).parent
out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
source = here / "entry.jpg"
assert source.stat().st_size <= 1_048_576, "entry image must stay under 1 MiB"
target = out / "entry.png"
shutil.copyfile(source, target)
print(f"wrote {target} ({target.stat().st_size} bytes)")
