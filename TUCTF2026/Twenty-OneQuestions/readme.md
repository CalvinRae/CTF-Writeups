# Twenty One Questions

This was listed as a binary exploitation challenge, which we connect to using netcat.  
Connecting allows us to ask 21 questions, and each one gives a random answer between Yes and No.  
This is the output when every input is "Test":

![The output repeatedly responds: The answer to "Test" is Yes/No.](Images/TOQTest.png)

Since the app repeats the input we give it, a reasonable first step is to check for a format string vulnerability:

![](Images/TOQPercentP.png)

While %p is ignored, %1$p, which was initially an attempt to read the 1st item on the stack, is repeated as "%1", missing out the dollar sign and everything after it.  
After some more experimentation, I find out that this was because the dollar sign was being interpreted as the start of command substitution, and that the app is vulnerable to command injection:

![The input ;ls returns app.py and flag.txt](Images/TOQls.png)

The contents of flag.txt are encoded in base64:

![](Images/TOQCiphertext.png)

Decoding this reveals the flag:

![](Images/TOQCyberChef.png)