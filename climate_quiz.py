score = 0  # Initial score

print("🎮 মেহজাবিনের জলবায়ু অভিযান 🎮\n")
player_name = input("তোমার নাম লিখো: ")

print("\nঅধ্যায় ১: বন্যা")
print("মেহজাবিন দেখে, চারপাশে পানি! এখন সে কী করবে?")
print("1. পানিতে নেমে খেলা")
print("2. উঁচু জায়গায় আশ্রয় নেওয়া")

choice1 = input("তোমার উত্তর (1 বা 2): ")
if choice1 == "2":
    print("✅ সঠিক! মেহজাবিন নিরাপদে আশ্রয়ে পৌঁছাল।\n")
    score += 1
else:
    print("❌ ভুল! পানিতে নামা বিপজ্জনক হতে পারে।\n")

print("অধ্যায় ২: প্লাস্টিক দূষণ")
print("মেহজাবিন দেখে রাস্তায় অনেক প্লাস্টিক। সে কী করবে?")
print("1. প্লাস্টিক পুড়িয়ে ফেলবে")
print("2. কাপড়ের ব্যাগ ব্যবহার করবে")

choice2 = input("তোমার উত্তর (1 বা 2): ")
if choice2 == "2":
    print("✅ সঠিক! পরিবেশ রক্ষা হলো।\n")
    score += 1
else:
    print("❌ ভুল! প্লাস্টিক পোড়ানো বায়ু দূষণ ঘটায়।\n")

print("অধ্যায় ৩: হিটওয়েভ")
print("মেহজাবিন প্রচণ্ড গরমে বাইরে যাচ্ছে। সে কী করবে?")
print("1. বেশি পানি খাবে ও ছায়ায় থাকবে")
print("2. রোদে খেলতে যাবে")

choice3 = input("তোমার উত্তর (1 বা 2): ")
if choice3 == "1":
    print("✅ দারুন! মেহজাবিন নিজেকে রক্ষা করতে পারল।\n")
    score += 1
else:
    print("❌ ওহ না! রোদে যাওয়া বিপজ্জনক।\n")

# Final result
print("🏁 খেলা শেষ!")
print(f"{player_name}, তোমার স্কোর: {score}/3")

if score == 3:
    print("🌟 অভিনন্দন! তুমি এক জলবায়ু নায়ক/নায়িকা!")
elif score == 2:
    print("😊 ভালো চেষ্টা! তুমি জলবায়ু বন্ধু!")
else:
    print("😅 চলো আবার চেষ্টা করি এবং আরও শিখি!")

# Optionally, save results to a file for sharing
with open("climate_quiz_scores.txt", "a", encoding="utf-8") as file:
    file.write(f"{player_name}: {score}/3\n")
