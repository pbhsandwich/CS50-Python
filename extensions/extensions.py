answer = input("Type a filename: ")
answer = answer.strip().lower()

if answer.endswith(".gif"):
    print("image/gif")
elif answer.endswith(".jpg") or answer.endswith(".jpeg"):
    print("image/jpeg")
elif answer.endswith("png"):
    print("image/png")
elif answer.endswith(".pdf"):
    print("application/pdf")
elif answer.endswith(".txt"):
    print("text/plain")
elif answer.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")
