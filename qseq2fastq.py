#!/usr/bin/env python3

import os, sys, random, gzip, argparse

parser = argparse.ArgumentParser(description=
                                 'This script takes as input a QSEQ file and converts it into a FASTQ file.')

parser.add_argument('-i', type=str, metavar='infile', required=True, help='Name of input QSEQ file.')
parser.add_argument('-o', type=str, metavar='outfile', required=True, help='Name of output FASTQ file')
args = parser.parse_args()

print('\nConverting QSEQ file...')
print('\nReads processed:')

count = 0
infile = open(args.i,'r')
outfile = open(args.o,'w')

for line in infile:
    count += 1
    if count%100000 == 0:
        print('\t'+str(count))
    data = line.split()
    outfile.write('@'+':'.join(data[0:8])+'\n')
    outfile.write(data[8]+'\n')
    outfile.write('+\n')
    outfile.write(data[9]+'\n')
outfile.close()

print('\nProcessed '+str(count)+' reads')
print('\nFinished!!\n\n')
                  
    
