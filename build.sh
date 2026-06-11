#!/bin/sh
set -e
SRC="rideshare_lib.c"
if [ "$(uname)" = "Darwin" ]; then
  clang -dynamiclib -o librideshare.dylib "$SRC"
  echo "Built librideshare.dylib"
else
  gcc -shared -fPIC -o librideshare.so "$SRC"
  echo "Built librideshare.so"
fi
