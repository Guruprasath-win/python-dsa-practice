print(''' 
                         8                  8
                             $$$$$$$$$$$$$
                      8      $$$$$$$$$$$$$       8
                             $$$$$$$$$$$$$
                  8          $$$$$$$$$$$$$          8
                             $$$$$$$$$$$$$
          $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
          $$;;; ':$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$: ;;;$
          $$$$$$:, ':$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$:'  .$$$$
          $$$$$$$$.   ':$$$$$$$$$$$$$$$$$$$$$$$$$. '  :'$$$$$
                   ` :    :  $$$$$$$: '.$$   : '    :'
                 8    `:    :.:$$$$:  ;:$$:'    : .'  8
                        `.   . . .'  . ' '     :
                   8      : .       :     .: '       8
                           ` : .    :  . ,         8
                      8      $' .  . . . $
                        8    $:         :$     8
                           8 $.         .$ 8
                             $$:   .   :$$
                             $$$:     .'$$
                             $$$  ' `  :$$
                             $$         :$
                             $$      :  .$
                             $$.      .  $
                             $$$.      .;$
                             $$$$$.     ;$
                             $$$$$$.   ,$$
                             $$$$$`    $$$
                             $$$$$:   `$$$
                             $$$$$,   .$$$
                             $$$$$$.   $$$
                             $$$$$$$. .$$$
                             $$$$$$$. .$$$
                             $$$$$$'.  .$$
                             $$$$$$.. .$$$
                             $$$$$$$ .$$$$
                             $$$$$$$$$$$$$
                             $$$$$$$$$$$$$
                             $$$$$$$$$$$$$
                             $$$$$$$$$$$$$
                             $$$$$$$$$$$$$
                             $$$$$$$$$$$$$
                            $$$$$$$$$$$$$$$
                           $$$$$$$$$$$$$$$$$
                          $$$$$$$$$$$$$$$$$$$
                          $$$$$$$$$$$$$$$$$$$
                          $$$$$$$$$$$$$$$$$$$ ''')
print("welcome to jesus protecter Your mission is to protect jesus from the evil king herod")
a=input("what is your name ?")
print(f"welcome {a} to the game")
b=input("you are in a dark room there is a door to your left and right which one do you choose ?")
if b=="left":
    print("you have moved to next round")
    c=(input("you have entered a river swim or walk which one do you choose ?"))
    if c=="swim":
        print("you have been killed by the crocodiles and lost the game")
    elif c=="walk":
        print("you have moved to next round")
        d=input("you have entered a room with a monster do you fight or run ?")
        if d=="fight":
            print("you have killed the monster and moved to next round")
            e=input("you have entered a room with a treasure chest do you open it or leave it ?")
            if e=="open":
                print("you have found the treasure and won the game")
            elif e=="leave":
                print("you have left the treasure and lost the game")
        elif d=="run":
            print("you have run away from the monster and lost the game")
elif b=="right":
    print("you have entered a room full of water you are drowned to death")   
