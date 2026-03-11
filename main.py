import matplotlib.pyplot as plt
import enchant

def get_frequencies():
    let_freq = {}
    let_by_pos_freq = {}

    file = open("wordlist.txt", "r")

    words = file.readlines()[1].split(" ")

    for word in words:
        for i in range(5):
            if word[i] not in let_freq:
                let_freq[word[i]] = 1
            else:
                let_freq[word[i]] += 1

            if i not in let_by_pos_freq:
                let_by_pos_freq[i] = {}
            
            if word[i] not in let_by_pos_freq[i]:
                let_by_pos_freq[i][word[i]] = 1
            else:
                let_by_pos_freq[i][word[i]] += 1

    let_freq = dict(sorted(let_freq.items(), key=lambda item: item[1]))

    #Best word based on letter frequency is "oater" or "orate"
    plt.bar(let_freq.keys(), let_freq.values())
    plt.title("Letter Frequency")
    plt.xlabel("Letter")
    plt.ylabel("Frequency")
    plt.show()

    # S by a wide margin but followed by CBT
    # AORE
    # AOIER
    # ENSI
    # EYTRL
    for i in range(5):
        let_by_pos_freq[i] = dict(sorted(let_by_pos_freq[i].items(), key=lambda item: item[1]))

        plt.bar(let_by_pos_freq[i].keys(), let_by_pos_freq[i].values())
        plt.title(f"Letter Frequency at Position {i + 1}")
        plt.xlabel("Letter")
        plt.ylabel("Frequency")
        plt.show()

def check_valid(word):
    d = enchant.Dict("en_US")
    return d.check(word)

def check_top():
    letters = [['S'], ['A', 'O', 'R', 'E'], ['A', 'O', 'I', 'E', 'R'], ['E', 'N', 'S', 'I'], ['E', 'Y', 'T', 'R', 'L']]

    # check all combinations of the top letters
    for a in letters[0]:
        for b in letters[1]:
            for c in letters[2]:
                for d in letters[3]:
                    for e in letters[4]:
                        word = a + b + c + d + e
                        if check_valid(word):
                            print(word)
    # Saint, Sorer, Seine, Serer

if __name__ == "__main__":
    #get_frequencies()
    check_top()