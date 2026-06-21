#!/usr/bin/env python3
"""Morsify — Text to Morse code. HamdenTwins Digital. MIT. v1.0.0"""
import sys, argparse
V="1.0.0"
MORSE = {'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',' ':'/','.':'.-.-.-',',':'--..--','?':'..--..',"'":'.----.','!':'-.-.--','/':'-..-.','(': '-.--.',')':'-.--.-','&':'.-...',':':'---...',';':'-.-.-.','=':'-...-','+':'.-.-.','-':'-....-','_':'..--.-','"':'.-..-.','$':'...-..-','@':'.--.-.'}
REVERSE = {v:k for k,v in MORSE.items()}
def main():
    p = argparse.ArgumentParser(description=f"Morsify v{V}")
    p.add_argument("text",nargs="*",help="Text to convert (or stdin)")
    p.add_argument("--decode","-d",action="store_true",help="Morse to text")
    p.add_argument("--play","-p",action="store_true",help="Play morse as sound")
    a = p.parse_args()
    text = " ".join(a.text).upper() if a.text else sys.stdin.read().upper()
    if a.decode:
        print(" ".join(REVERSE.get(c, c) for c in text.split()))
    else:
        print(" ".join(MORSE.get(c, c) for c in text))

if __name__=="__main__": main()
