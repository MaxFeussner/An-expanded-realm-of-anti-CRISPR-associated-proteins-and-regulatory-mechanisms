from Bio import SeqIO
import re
import os
from Bio.SeqRecord import SeqRecord
from Bio.Seq import Seq
from Bio import AlignIO
from Bio.Align import MultipleSeqAlignment


def calculate_cm_data(path_to_cluster, e_value_threshold):
    path_to_cm = path_to_cluster + '.cm'
    if not os.path.isfile(path_to_cm):
        cmd_build = f'cmbuild -F {path_to_cm} {path_to_cluster}.stk'
        os.system(cmd_build)
        cmd_calibrate = f'cmcalibrate {path_to_cm}'
        os.system(cmd_calibrate)
    if str(e_value_threshold) in path_to_cluster:
        path_to_align = path_to_cluster + '.align'
    else:
        path_to_align = path_to_cluster + f'_{e_value_threshold}' + '.align'
    if not os.path.isfile(path_to_align):
        cmd_search = f'cmsearch -E 10 --toponly --incE {e_value_threshold} -A {path_to_align} {path_to_cm} ' \
                     f'{database_file} > {path_to_cluster}_{e_value_threshold}.result'
        os.system(cmd_search)
    # Maybe Build second CM out of path_to_align to include only real found e-value motifs but think about Cluster to
    # avoid double naming with e-value,
    path_to_cm1 = path_to_cluster + f'_{e_value_threshold}' + '_1.cm'
    if not os.path.isfile(path_to_cm1):
        cmd_build = f'cmbuild -F {path_to_cm1} {path_to_align}'
        os.system(cmd_build)
        cmd_calibrate = f'cmcalibrate {path_to_cm1}'
        os.system(cmd_calibrate)
    if str(e_value_threshold) in path_to_cluster:
        path_to_align_1 = path_to_cluster + '_1.align'
    else:
        path_to_align_1 = path_to_cluster + f'_{e_value_threshold}' + '_1.align'
    if not os.path.isfile(path_to_align_1):
        cmd_search = f'cmsearch -E 10 --toponly --incE {e_value_threshold} -A {path_to_align_1} {path_to_cm1} '\
                     f'{database_file} > {path_to_cluster}_{e_value_threshold}_1.result'
        os.system(cmd_search)


aca = 'Aca1'
threshold_incE = 0.001
database_file = f'{aca}/Aca1_operons_plus_2k.fa'
start_file = f'{aca}/{aca}_workflow/{aca}_100_upstream.fa.motif.h2_1.out/results/result'
'Aca1/Aca1_workflow/Aca1_100_upstream.fa.motif.h2_1.out/results/result.stk'
calculate_cm_data(start_file, threshold_incE)
