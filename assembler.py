#!/usr/bin/env python3
"""Hack assembler. Usage: python assembler.py Box.asm"""
from pathlib import Path
import sys
DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011", "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
COMP = {
 "0":"0101010","1":"0111111","-1":"0111010","D":"0001100","A":"0110000","M":"1110000",
 "!D":"0001101","!A":"0110001","!M":"1110001","-D":"0001111","-A":"0110011","-M":"1110011",
 "D+1":"0011111","A+1":"0110111","M+1":"1110111","D-1":"0001110","A-1":"0110010","M-1":"1110010",
 "D+A":"0000010","D+M":"1000010","D-A":"0010011","D-M":"1010011","A-D":"0000111","M-D":"1000111",
 "D&A":"0000000","D&M":"1000000","D|A":"0010101","D|M":"1010101"
}
def assemble(text):
    lines=[]
    for n, raw in enumerate(text.splitlines(),1):
        line=raw.split("//",1)[0].strip()
        if line: lines.append((n,line))
    symbols={"SP":0,"LCL":1,"ARG":2,"THIS":3,"THAT":4,"SCREEN":16384,"KBD":24576}
    symbols.update({f"R{i}":i for i in range(16)})
    instructions=[]; pc=0
    for n,line in lines:
        if line.startswith("(") and line.endswith(")"):
            label=line[1:-1].strip()
            if not label or label in symbols: raise ValueError(f"Line {n}: invalid/duplicate label {label}")
            symbols[label]=pc
        else:
            instructions.append((n,line)); pc+=1
    output=[]; next_var=16
    for n,line in instructions:
        if line.startswith("@"):
            symbol=line[1:].strip()
            if symbol.isdigit(): value=int(symbol)
            else:
                if symbol not in symbols: symbols[symbol]=next_var; next_var+=1
                value=symbols[symbol]
            if not 0<=value<=32767: raise ValueError(f"Line {n}: address out of range")
            output.append(f"{value:016b}")
        else:
            if line.count("=")>1 or line.count(";")>1: raise ValueError(f"Line {n}: malformed C-instruction")
            dest,rest=line.split("=",1) if "=" in line else ("",line)
            comp,jump=rest.split(";",1) if ";" in rest else (rest,"")
            dest,comp,jump=dest.strip(),comp.strip(),jump.strip()
            if dest not in DEST or comp not in COMP or jump not in JUMP:
                raise ValueError(f"Line {n}: invalid C-instruction: {line}")
            output.append("111"+COMP[comp]+DEST[dest]+JUMP[jump])
    return "\n".join(output)+"\n"
def main():
    if len(sys.argv)!=2: raise SystemExit("Usage: python assembler.py <file.asm>")
    path=Path(sys.argv[1])
    try:
        result=assemble(path.read_text(encoding="utf-8"))
        target=path.with_suffix(".hack")
        target.write_text(result,encoding="ascii")
        print(f"Created {target} ({len(result.splitlines())} instructions)")
    except (OSError,ValueError) as error: raise SystemExit(f"Assembler error: {error}")
if __name__=="__main__": main()
