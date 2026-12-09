class Solution:
    def fullJustify(self, words, maxWidth):
        result = []
        i = 0
        while i < len(words):
            line = []
            letters = 0
            while i < len(words) and letters + len(words[i]) + len(line) <= maxWidth:
                line.append(words[i])
                letters += len(words[i])
                i += 1
            if i == len(words) or len(line) == 1:
                text = " ".join(line)
                text += " " * (maxWidth - len(text))
            else:
                spaces = maxWidth - letters
                gaps = len(line) - 1
                space_each = spaces // gaps
                extra = spaces % gaps
                text = ""
                for j in range(gaps):
                    text += line[j]
                    text += " " * (space_each + (1 if j < extra else 0))
                text += line[-1]
            result.append(text)
        return result
