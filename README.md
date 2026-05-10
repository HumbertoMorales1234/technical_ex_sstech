# Technical Exercise SSTech

Technical Assesment Excersices 

**Assignment Part 1**

You work for the CIA. You are given a software engineering assignment related to processing classified documents.

You are given a task to build a program that can be demoed to process classified documents (text format) and remove censored text.

Definition:

The program will remove given keywords and phrases from document text and insert XXXX at the locations where the text was removed.

Input parameters:

1. String of keywords and phrases – a string of censored keywords and phrases separated by spaces or commas. Phrases will be enclosed in single or double-quotes. Some examples:

Hello world “Boston Red Sox”, ‘Pepperoni Pizza’, ‘Cheese Pizza’, beer

2. Document text – the original document text that needs the provided keywords and phrases removed (masked out).

Returns:

Document text with indicated keywords and phrases removed and replaced with XXXX.

**Assignment Part 2**

Your boss is pleased with your solution. However, they cannot unredact the document text to see the classified details. Extend your solution to part 1 to support unredacting a document using a key.

Definition:

The program will accept a key that can be used to unredact a document text.

Input parameters:

1. A key – a string (does not need to be truly cryptographic) that can be used to unredact the text in the second parameter.
2. Document text – Redacted document text to be unredacted using the given key.

Returns:

Document text with unredacted content.

**Assignment Part 3**

As an extension to parts one and two, you’ve been asked to store the documents and make them searchable by the keywords that were redacted from them. Be prepared to discuss how you’d design this system. How would you store the data? How would you make it searchable? How would you expose it to external consumers? *Don’t worry about implementing anything for this section.*