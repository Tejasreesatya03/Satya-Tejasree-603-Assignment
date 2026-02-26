# ------------------------------
# MRJob Word Count for Colab
# ------------------------------

from mrjob.job import MRJob
import re
import sys

class MRWordCount(MRJob):
    """
    MapReduce job to count occurrences of each word in file1.txt
    """

    def mapper(self, _, line):
        # Extract words (letters only) and lowercase
        words = re.findall(r'\b[a-zA-Z]+\b', line.lower())
        for word in words:
            yield word, 1

    def reducer(self, word, counts):
        # Sum counts for each word
        yield word, sum(counts)

# ------------------------------
# Colab-friendly execution
# ------------------------------
if __name__ == '__main__':
    # Only pass the actual input files (ignores Colab '-f' argument)
    MRWordCount.run()
