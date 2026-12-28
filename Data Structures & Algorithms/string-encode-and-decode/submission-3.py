import base64
class Solution:

    def encode(self, strs: List[str]) -> str:
        out = bytearray()
        out += len(strs).to_bytes(4, "big")
        for s in strs:
            raw = s.encode("utf-8")
            out += len(raw).to_bytes(4, "big")
            out += raw
        result = base64.b64encode(out).decode("ascii")
        print(f'{result}')
        return result

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        buf = base64.b64decode(s.encode("ascii"))
        count = int.from_bytes(buf[0:4], "big")
        print(f'{count}')
        pos = 4
        res = []
        for _ in range(count):
            length = int.from_bytes(buf[pos:pos + 4], "big")
            print(f'{length}')
            pos += 4
            res.append(buf[pos:pos + length].decode("utf-8"))
            pos += length
        return res
