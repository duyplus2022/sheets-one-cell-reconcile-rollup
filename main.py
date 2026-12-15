import os

ENTRY = """One cell in D2 cleans and rolls up a messy export in A2:B1000.
Paste this formula in D2:
=LET(r,A2:B1000,v,MAP(INDEX(r,,1),LAMBDA(x,PROPER(TRIM(TO_TEXT(x))))),a,MAP(INDEX(r,,2),LAMBDA(x,IFERROR(VALUE(REGEXREPLACE(TO_TEXT(x),"[^0-9.\\-]","")),0))),f,FILTER(HSTACK(v,a),v<>""),u,UNIQUE(INDEX(f,,1)),t,MAP(u,LAMBDA(k,SUM(FILTER(INDEX(f,,2),INDEX(f,,1)=k)))),SORT(HSTACK(u,t),2,FALSE))
It skips blanks, trims/PROPER-cases vendors, strips $ and commas from amounts (TBD=0), sums per vendor, sorts high to low.
Example: "  acme  "|"$1,200"; "Beta"|" 450 "; blank; "ACME"|"300"; "beta "|"-$50.50"; "Acme"|"TBD".
Result: Acme 1500, Beta 399.5.
Use it for: a weekly messy bank/CSV export. No helper columns, no fill-down, no pivot rebuild.
Fixes: #REF!: clear D2:E below. Size mismatch: match A2:B1000 bounds. #N/A: need 1+ non-blank vendor. ($100) reads positive: replace "(" with "-" first. EU Sheets: use ";" separators."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
