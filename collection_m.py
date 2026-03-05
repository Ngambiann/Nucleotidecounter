from collections import Counter
dna_seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
total_counts=Counter(dna_seq)
print(total_counts)
print(total_counts['C'])
