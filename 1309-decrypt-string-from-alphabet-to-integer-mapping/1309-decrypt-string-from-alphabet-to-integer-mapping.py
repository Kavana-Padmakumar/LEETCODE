class Solution:
    def freqAlphabets(self, s: str) -> str:
        result = []
        index = 0
        string_length = len(s)
      
        while index < string_length:
           
            if index + 2 < string_length and s[index + 2] == '#':
                two_digit_num = int(s[index:index + 2])
                letter = chr(two_digit_num + ord('a') - 1)
                result.append(letter)
                index += 3
            else:
                single_digit_num = int(s[index])
                letter = chr(single_digit_num + ord('a') - 1)
                result.append(letter)
                index += 1
        return ''.join(result)
