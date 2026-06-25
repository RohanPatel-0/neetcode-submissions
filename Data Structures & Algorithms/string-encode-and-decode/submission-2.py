class Solution:

    def encode(self, strs: List[str]) -> str:

        string_builder = []
        for i in strs:
            length = len(i)
            string_builder.append(str(length))
            string_builder.append("#")
            string_builder.append(i)

        return "".join(string_builder)


    def decode(self, s: str) -> List[str]:

        list_of_words = []

        itera = 0

        while itera < len(s):
            length = []
            while s[itera] != "#":
                length.append(s[itera])
                itera += 1
            
            itera += 1
            length = int("".join(length))

            builder = []
            while length > 0:
                builder.append(s[itera])
                itera += 1
                length -= 1
            word = "".join(builder)
            list_of_words.append(word)
        return list_of_words
            


