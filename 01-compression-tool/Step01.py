
def readFile(file_path):
    with  open(file_path , mode='rb') as f:
        data = f.read()
    return data

def freqTable(data):
    freq = {}
    for x in data:
        if x in freq:
            freq[x] +=1
        else :
            freq[x] =1
    return freq        
    

raw_bytes = readFile(r"E:\Projects\Compression_Tool\test.txt")
freq_table = freqTable(raw_bytes)
print(freq_table)





