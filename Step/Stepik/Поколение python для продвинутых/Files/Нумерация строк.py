with (open('input.txt', 'r', encoding='utf-8') as inp,
    open('output.txt', 'w', ) as out):
    for ind, line in enumerate(inp):
        print(str(ind + 1) + ')', line.rstrip(), file=out)
