def get_names (file_name):
    names = []
    with open('data/' + file_name, encoding='utf-8') as names_file:
        lines = names_file.readlines()
        # lines = names_file.read().split()
        for line in lines:
            new_line = ''
            for i in line:
                if i.isalpha():
                    new_line += i
            if new_line.isalpha():
                names.append(new_line)
        #file_names.write(names)
    return names

if __name__ == '__main__':
    cleared_names = get_names('names.txt')
    for i in cleared_names:
        print(i)
    #print(cleared_names)
