

f = open("sample.txt", 'r') # by default mode is 'r' which is read mode; even if we didn't mention that explicitly

# for each in f:
# 	print (each)
# 	break;

# print (next(f))

# print (next(f))

# print (next(f))
# print (next(f))

# print ("-=================")



# read_f = f.read() # which will read the ENTIRE content of the file in single go. 
# print (type(read_f))

# #print (read_f)

# print ("hell pytthon")

# f.seek(0) # 

# for each in f.read():
# 	print ("hello")
# 	print (each)
# 	break;


# f.seek(0)
# for each in f.read():
# 	print (each, end = "---")



# s = ["hello"]

# def fun():
# 	for each in s:
# 		yield each

# f = fun()

# print (next(f))


# s = "helo"

# new_iter = iter(s)

# print (next(new_iter))


f = open("sample.txt", mode = 'rt', encoding= 'utf-8') 

print (f) # meta data information; 


print (f.read())

print (f.tell())

f.seek(1000)

print (f.tell())

f.seek(0)

print (f.tell())

for each in f.read():
	print (each)

print (f.tell())

f.seek(0)
print (f.read(), end = "\n")

print (f.read())

print ("===================================")
# read function basically gonna read the entire data as a string

# readline' this will read the data line by line
f.seek(0)

# for each in f.readline():
# 	print (each)
# 	break;

# print (f.read())

print (f.readline(), end = "\n")

print (f.readline())

print (f.readline())


print (f.readlines()) # each line as an element of a list


# iterable Vs Iterator

s = "hello"
# print (next(s)) # str is not an iterator; that means, what is it? what does it mean?

a  = [1,23,3]
b = [3,4,5]
c = []
for i,j in zip(a,b):
	c.append(i*j)

d  = iter(c)
print(next(d))

print ("==================================")
# write , writeline and writelines

f.seek(100)

sample = f.read()

f2 = open("data3.txt", 'w', encoding = 'utf-8')

#f2.write(sample)

f2.writelines(sample)

f3 = open("datat.txt", 'w', encoding = 'utf-8')

list_ = ["a\n", "b", "c"]

f3.writelines(list_)


# modes : 'r', 'w', 'r+', 'w+', 'a', "a+"
# binary data: 'rb','wb', 'ab', 'rb+'

'''

			File Must Exist?	Deletes?	Can Read?	Can Write?		Writes at end only?
Modes
=====
r 				YES				NO				YES			NO				NO
w 				NO				YES				NO			YES				NO
a 				NO				NO				NO			YES				YES
r+				YES 			NO 				YES 		YES 			NO
w+				NO 				YES 			YES 		YES 			NO
a+				NO     			NO     			YES 		YES  			YES


'''

print ("+++++++++++++++++++++++++++++++++++++++")

with open("data4.txt", 'rt') as f:
	print (f.read())

# Read the test, Cannot write, File must be exist

with open("data4.txt", 'rb') as f:
	print (f.read())

# reads bytes; cannot write

with open("data4.txt", 'w') as f:
	f.write("New content is replace with whole content")

# Delete old content; Write new content; Creates new file if one that doesn't exist

with open("data4.txt", 'wb') as f:
	f.write(b"New content is replace with binary content")


with open("data4.txt", 'w+') as f:
	f.write("new w+")
	#f.seek(0)
	print (f.read())

# Deletes old content and replace with new content ; can read&write

with open("data4.txt", 'r+') as f:
	f.write("New content is replace with whole content using r+")
	f.seek(0)
	print (f.read())
