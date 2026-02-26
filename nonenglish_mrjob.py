from mrjob.job import MRJob
import re
from spellchecker import SpellChecker

class MRNonEnglishWordCount(MRJob):
    """
    MapReduce job to count non-English words from file2.txt
    """

    # Initialize English dictionary
    spell = SpellChecker(language='en')

    def mapper(self, _, line):
        # Extract words (letters only)
        words = re.findall(r'\b[a-zA-Z]+\b', line)
        for word in words:
            # Check if NOT an English word
            if word.lower() not in self.spell:
                yield word, 1

    def reducer(self, word, counts):
        # Sum counts for each non-English word
        yield word, sum(counts)

if __name__ == '__main__':
    MRNonEnglishWordCount.run()
