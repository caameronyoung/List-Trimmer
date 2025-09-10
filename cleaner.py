mess = open('uncleaned.txt').read() ## import the big jumble
messCut = mess.split('\n---\n') # look at everything after --- isolated
working = messCut[1].split('\n') # put each line in an own element
apostrophe = "'"

f = open('blank.txt', 'w')
for word in range(0, len(working)):
    if (len(working[word]) == 7): # look at 7 letters
        if apostrophe not in working[word]: # 7 letters no apostrophe, ie no plurals or funny ones
            f.write(working[word]) #new entry in a blank text doc
            f.write('\n') #so the next input goes on a new line 