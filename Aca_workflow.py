from Bio import SeqIO
from Bio.Seq import Seq
import subprocess
import os


off_set = 2000
clustered_dict = {}
search_length = 100
tss_dict = {}
data = []
for i in range(1, 2):
    aca = f'Aca{i}'
    dir_name = f'Aca{i}/{aca}_workflow/'
    output_file = dir_name + f'{aca}_{search_length}_upstream.fa'
    tss_file = dir_name + f'{aca}_{search_length}_upstream.tss'
    whole_operon_file = f'Aca{i}/Aca{i}_operons_plus_2k.fa'
    if not os.path.isdir(dir_name):
        os.mkdir(dir_name)
    if os.path.isfile(whole_operon_file):
        for operons in SeqIO.parse(whole_operon_file, "fasta"):
            clustered_dict[operons.name] = str(operons.seq)
        with open(output_file, 'w') as file:
            for name, value in clustered_dict.items():
                if len(value) > off_set and 'ATG' in value[off_set - 5:off_set + 5]:
                    file.write(f'>{name}\n')
                    file.write(value[off_set - search_length:off_set + 5] + '\n')

        cmd_cmfinder = f'perl /home/maximilian/cmfinder-0.4.1.18/bin/cmfinder04.pl {output_file}'
        os.system(cmd_cmfinder)



