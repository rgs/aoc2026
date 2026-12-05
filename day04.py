#!python

import re

def match(segments):
    for i in range(len(segments[0])):
        color = segments[0][i]
        for segment in segments:
            overlaps = i < len(segment)
            if color == '?':
                color = segment[i] if overlaps else '-'
            if color != '?' and overlaps and segment[i] not in {color, '?'}:
                return False
    return True

def program_length(barcode):
    l = len(barcode)
    for segment_length in range(1, l):
        r = "(" + ("." * segment_length) + ")"
        segments = [s for s in re.split(r, barcode) if s != ""]
        if match(segments):
            return segment_length
    return l

def test_program_length_no_wildcards():
    assert program_length("rrr") == 1
    assert program_length("rrb") == 3
    assert program_length("roy") == 3
    assert program_length("royroy") == 3
    assert program_length("royroyroy") == 3
    assert program_length("royrob") == 6
    assert program_length("royrbv") == 6
    assert program_length("rororb") == 6
    assert program_length("rororbrororby") == 13

def test_program_length_wildcards():
    assert program_length("roy???") == 3
    assert program_length("roy??b") == 6
    assert program_length("ro???") == 2
    assert program_length("b?v") == 3  # bbv, etc.
    assert program_length("b??v") == 2  # bv
    assert program_length("?vb?") == 2
    assert program_length("o??v???y") == 5  # ovyvo
    assert program_length("??bg?v??") == 4  # bvbg
    assert program_length("??b?????") == 1
    assert program_length("???") == 1

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        barcodes = [b for b in file.read().split("\n") if b != ""]
    total_instructions_required = 0
    for barcode in barcodes:
        total_instructions_required += program_length(barcode)
    print("Total number of instructions:", total_instructions_required)
