#!/usr/bin/env python
# coding: utf-8

# In[10]:


import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import matplotlib.pyplot as plt

def calculate_gc_ratio(sequence):
    gc_count = 0
    for base in sequence:
        if base in ['G', 'C']:
            gc_count += 1
    gc_ratio = (gc_count / len(sequence)) * 100 
    return round(gc_ratio, 2)

def compare_dna_sequences(seq1, seq2):
    min_length = min(len(seq1), len(seq2))
    differences = 0
    for i in range(min_length):
        if seq1[i] != seq2[i]:
            differences += 1
    similarity_score = (min_length - differences) / min_length * 100 
    gc_ratio_seq1 = calculate_gc_ratio(seq1)
    gc_ratio_seq2 = calculate_gc_ratio(seq2)
    return differences, round(similarity_score, 2), gc_ratio_seq1, gc_ratio_seq2

def check_relationship(seq1, seq2):
    seq1 = seq1.replace(" ", "")
    seq2 = seq2.replace(" ", "")
    
    differences, similarity_score, gc_ratio_seq1, gc_ratio_seq2 = compare_dna_sequences(seq1, seq2)
    
    if abs(gc_ratio_seq1 - gc_ratio_seq2) < 10 and similarity_score > 90:
        messagebox.showinfo("Relationship Result", "These two DNA sequences may be closely related.")
    else:
        messagebox.showinfo("Relationship Result", "These two DNA sequences cannot be closely related.")
        
    labels = ['Sequence 1', 'Sequence 2']
    gc_ratios = [gc_ratio_seq1, gc_ratio_seq2]

    plt.bar(labels, gc_ratios, color=['blue', 'green'])
    plt.ylabel('GC Ratio (%)')
    plt.title('Guanine-Cytosine (GC) Ratio Comparison') 
    plt.ylim(0, 100)
    plt.show()

def analyze_sequences():
    sequence1 = entry_sequence1.get().upper()
    sequence2 = entry_sequence2.get().upper()

    check_relationship(sequence1, sequence2)

window = tk.Tk()
window.title("DNA Sequence Analyzer")

label_sequence1 = ttk.Label(window, text="Enter the first DNA sequence:")
label_sequence1.grid(row=0, column=0, padx=10, pady=5)
entry_sequence1 = ttk.Entry(window)
entry_sequence1.grid(row=0, column=1, padx=10, pady=5)

label_sequence2 = ttk.Label(window, text="Enter the second DNA sequence:")
label_sequence2.grid(row=1, column=0, padx=10, pady=5)
entry_sequence2 = ttk.Entry(window)
entry_sequence2.grid(row=1, column=1, padx=10, pady=5)

button_analyze = ttk.Button(window, text="Analyze Sequences", command=analyze_sequences)
button_analyze.grid(row=2, column=0, columnspan=2, padx=10, pady=5)

window.mainloop()

