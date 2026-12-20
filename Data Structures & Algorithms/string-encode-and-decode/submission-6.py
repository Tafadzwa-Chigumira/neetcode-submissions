class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs:
            encoded_string += s + "5#5#"

        return encoded_string

    def decode(self, s: str) -> List[str]:
        new_decoded_string = s.split("5#5#")
        decoded_string = new_decoded_string[::-1][1:][::-1]


        return decoded_string

