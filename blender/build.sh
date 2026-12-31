#!/bin/sh
# Rebuild every model and the classroom light (needs Blender). About two minutes on an M3.
cd "$(dirname "$0")/.."; B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
for k in pens things; do "$B" -b --factory-startup --python blender/props.py -- "$PWD" $k; done
for k in head body hair; do "$B" -b --factory-startup --python blender/people.py -- "$PWD" $k; done
"$B" -b --factory-startup --python blender/room.py -- "$PWD" 3072 72
