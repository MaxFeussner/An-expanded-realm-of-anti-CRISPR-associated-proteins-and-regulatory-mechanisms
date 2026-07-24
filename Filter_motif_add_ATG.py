from Bio import SeqIO
from Bio.Seq import Seq
import os


def parse_motif_file(bed_file_path):
    cmfinder_dict = {}
    # Open the BED file in read mode
    with open(bed_file_path, 'r') as bed_file:
        # Read each line of the file
        for line in bed_file:
            # Split the line into individual columns
            if '#=GS' in line and 'WT' in line:
                line_split = line.split(' ')
                operon_id = line_split[1].split('-')[0]
                cmfinder_score = float(line_split[-1].split('\n')[0])
                if cmfinder_score >= 0.95:
                    cmfinder_dict[operon_id] = [cmfinder_score]
            elif '#=GS' in line and 'DE' in line:
                line_split = line.split('\t')[0].split(' ')
                operon_id = line_split[1].split('-')[0]
                for thing in line_split:
                    if '..' in thing:
                        position = thing.split('..')
                        if operon_id in cmfinder_dict.keys():# and int(position[0]) >= 20:
                            cmfinder_dict[operon_id].extend(position)
            elif '#=GR' in line:
                line_split = line.split('\t')[0].split(' ')
                operon_id = line_split[1].split('-')[0]
                bp = line.count('<')
                if operon_id in cmfinder_dict.keys():
                    cmfinder_dict[operon_id].append(bp)
            elif '#=GC SS_cons' in line:
                bp_consensus = line.count('<')
                mismatch = 2
    filtered_motifs = {}
    for operon_name, motif_data in cmfinder_dict.items():
        if bp_consensus - motif_data[-1] <= mismatch:
            filtered_motifs[operon_name] = motif_data
    return filtered_motifs


search_length = 100
aca = 'Aca1'
dir_name = f'{aca}/{aca}_workflow/'

fasta_file = dir_name + f'{aca}_{search_length}_upstream.fa'

motif_file = f'{aca}/{aca}_workflow/{aca}_100_upstream.fa.motif.h2_1'

motif_dict = parse_motif_file(motif_file)

fasta_dict = {}
for operons in SeqIO.parse(fasta_file, "fasta"):
    fasta_dict[str(operons.name).split('-')[0]] = str(operons.seq)

with open(f'{motif_file}.fa', 'w') as file:
    for keys, sequences in motif_dict.items():
        if len(sequences) > 1 and keys in fasta_dict.keys():
            file.write(f'>{keys}\n')
            sequence_start = int(sequences[1])
            file.write(fasta_dict[keys][sequence_start:] + '\n')

cmd_locarna = f'mlocarna --threads 8 --stockholm --write-structure {motif_file}.fa'
os.system(cmd_locarna)
print()
