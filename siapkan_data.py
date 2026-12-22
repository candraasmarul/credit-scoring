"""Mengambil sampel 150.000 pinjaman dari data mentah LendingClub (2,26 juta baris).

Cukup dijalankan sekali, kalau folder data/ belum ada.

Pakai: python siapkan_data.py [path atau URL accepted_2007_to_2018Q4.csv.gz]
"""
import sys
from pathlib import Path

import pandas as pd

SUMBER = ('https://h2o-public-test-data.s3.amazonaws.com/bigdata/laptop/lending-club/'
          'accepted_2007_to_2018Q4.csv.gz')
TUJUAN = 'data/pinjaman_36bulan_2013_2015.zip'
PER_TAHUN = 50_000

KOLOM = [
    'id', 'issue_d',
    # diketahui saat pengajuan
    'loan_amnt', 'purpose', 'annual_inc', 'dti', 'emp_length', 'home_ownership', 'fico_range_low',
    'earliest_cr_line', 'inq_last_6mths', 'mths_since_recent_inq', 'acc_open_past_24mths', 'delinq_2yrs',
    'mths_since_last_delinq', 'pub_rec', 'open_acc', 'total_acc', 'num_actv_rev_tl', 'mort_acc',
    'revol_bal', 'revol_util', 'percent_bc_gt_75', 'bc_open_to_buy', 'avg_cur_bal',
    # keputusan LendingClub
    'int_rate', 'sub_grade',
    # baru diketahui setelah pinjaman berjalan
    'loan_status', 'total_pymnt', 'total_rec_prncp', 'recoveries', 'collection_recovery_fee',
    'last_pymnt_d', 'last_fico_range_low',
]

bagian = []
# Dibaca per potongan supaya tetap jalan di laptop dengan RAM kecil.
for potongan in pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else SUMBER,
                            usecols=[*KOLOM, 'term', 'application_type'], dtype={'id': str}, chunksize=200_000):
    bagian.append(potongan[
        potongan['term'].str.strip().eq('36 months')
        & potongan['issue_d'].str[-4:].isin(['2013', '2014', '2015'])
        & potongan['application_type'].eq('Individual')
        & potongan['loan_status'].isin(['Fully Paid', 'Charged Off'])  # membuang 0,03% yang belum selesai
    ][KOLOM])

semua = pd.concat(bagian).astype({'id': int}).sort_values('id', ignore_index=True)
sampel = semua.groupby(semua['issue_d'].str[-4:]).sample(PER_TAHUN, random_state=42).sort_values('id')
Path(TUJUAN).parent.mkdir(exist_ok=True)
sampel.to_csv(TUJUAN, index=False,
              compression={'method': 'zip', 'archive_name': 'pinjaman_36bulan_2013_2015.csv'})
print(f'{len(semua):,} pinjaman memenuhi syarat, {len(sampel):,} disimpan ke {TUJUAN}')
