from Crypto.Cipher import Salsa20
import random






ctext1 = b"\xdb\r\x04\xe5y\xaf\x1f\xd1\x9d\xb7a\xef,\xdb\xbf7\x92\xa7\x01r\nz4I\xf0\xf1S&\xa7x\xb9\x95El\x1d\xb4m\x8afK7o\x8d\x80\xf5\xe3\x12\n\xa9\x98\x1fK\x8f_:C\x9f\x1f\xcc\xc9\x01p\xe3\xf1\xb3/:t\x1e\xd7w\xd4E\xa8m\x15\xb6\x16\xd3\xa2 \xbb\x97\xadq\xe9\xdb\xc1i\x00\xd4="
ctext2 = b"y\xaf\x1f\x04\xdb\r\x9d\xb7a\xbd>\x94\xac)\x93\xa7\x05xYh$W\xf5\xb4O`\xf0}\xb1\x91D/P\xa5k\xc3kM*c\xc2\x9e\xf8\xee[\x08\xb2\x89\x00A\x8fI/\x06\xcb\x01\xca\xc7B~\xac\xe2\xf4%odG\x84s\xddS\xedj]\xa7\x00\xd3\xa83\xad\xc0\xfem\xed\xcc\xd69\n\xc8\x7f&T\xbc$\x17\xe8}\xb3\xaez"
ctext3 = b"\xe5y\xaf\x1f\xd1\xdb\r\x04\x9d\xbah\xa3{\xd9\xa8w\xd6\xf0\x00`^<(V\xbc\xb8H`\xfez\xad\xd2\\c\\\xae%\x97g\x0c ,\x8d\x87\xfd\xe3\x13O\xbe\x83\x06@\x8fG5O\xcb\x01\xcb\xc2E6\xed\xed\xf7`?t[\xc7{\xd5C\xbe>Y\xab\x1f\x96\xfa"

list_of_ctext =[ctext1,ctext2,ctext3]
key = 15314557481696670998
key_bytes =key.to_bytes(32, byteorder='big')
#nonce_of_all = ctext1[:8] # I think this can be nonce
#print("length of the nonce" ,len(nonce_of_all)) # it is 8 bytes so it is the nonce

#cipher2 = Salsa20.new(key_bytes, nonce= nonce_of_all)
#plain2 = cipher2.decrypt(ctext1[8:])
#print(plain2.decode('UTF-8'))

key = 15314557481696670998
key_bytes =key.to_bytes(32, byteorder='big')
for ctext in list_of_ctext:
    print("iterating the text with number",list_of_ctext.index(ctext)+1)
    print()
    nonce_of_all= ctext[:8]
    cipher = Salsa20.new(key_bytes, nonce= nonce_of_all)
    for ctext_in in list_of_ctext:
        plain = cipher.decrypt(ctext_in[8:])
        print()
        print(f"Plain text of {list_of_ctext.index(ctext_in)+1} with nonce of {list_of_ctext.index(ctext)+1} ")
        print(plain.decode("UTF-8",errors="replace"))
        

#Only the first plain text is meaning full so the shared nonce is te cipher1's nonce.
# 
# 
# 
# 
# 
# 
nonce_of_all = ctext1[:8] # I think this can be nonce
cipher1 = Salsa20.new(key_bytes, nonce= nonce_of_all)
plain1 = cipher1.decrypt(ctext1[8:])
print(plain1.decode('UTF-8'))
x=b'\xdb\r\x04\xe5y\xaf\x1f\xd1'
#NOW I will manually correct the corrupted ctext2 and ctext3 by ordering their nonce's    
ctext2_correct = x + b"\x9d\xb7a\xbd>\x94\xac)\x93\xa7\x05xYh$W\xf5\xb4O`\xf0}\xb1\x91D/P\xa5k\xc3kM*c\xc2\x9e\xf8\xee[\x08\xb2\x89\x00A\x8fI/\x06\xcb\x01\xca\xc7B~\xac\xe2\xf4%odG\x84s\xddS\xedj]\xa7\x00\xd3\xa83\xad\xc0\xfem\xed\xcc\xd69\n\xc8\x7f&T\xbc$\x17\xe8}\xb3\xaez"
cipher2 = Salsa20.new(key_bytes, nonce= nonce_of_all)
plain2 = cipher2.decrypt(ctext2_correct[8:])
print ( plain2.decode("UTF-8"))

ctext3_correct = x + b"\x9d\xbah\xa3{\xd9\xa8w\xd6\xf0\x00`^<(V\xbc\xb8H`\xfez\xad\xd2\\c\\\xae%\x97g\x0c ,\x8d\x87\xfd\xe3\x13O\xbe\x83\x06@\x8fG5O\xcb\x01\xcb\xc2E6\xed\xed\xf7`?t[\xc7{\xd5C\xbe>Y\xab\x1f\x96\xfa"
cipher3 = Salsa20.new(key =key_bytes, nonce= nonce_of_all)
plain3 = cipher3.decrypt(ctext3_correct[8:])
print(plain3.decode("utf-8"))