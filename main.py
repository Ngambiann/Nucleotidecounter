#Using a for loop
dna_seq = "AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC"
counts={
  'A':0,
  'C':0,
  'G':0,
  'T':0
}

for each_nucleotide in dna_seq:
  if each_nucleotide in counts:
    counts[each_nucleotide]+=1

print(f'total Count:{counts}')