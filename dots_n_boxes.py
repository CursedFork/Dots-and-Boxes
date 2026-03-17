import random
import tkinter as tk
from tkinter import messagebox

CELL = 100
DOT_R = 6
EDGE_W = 12
ROWS = 3
COLS = 5

WINDOW_W = 900
WINDOW_H = 700

PLAYER_COLORS = ["blue","red"]


class StartMenu:

    def __init__(self,master):

        self.master = master
        master.title("Math Dots & Boxes")
        master.geometry(f"{WINDOW_W}x{WINDOW_H}")
        master.resizable(False,False)

        self.canvas = tk.Canvas(master,width=WINDOW_W,height=WINDOW_H)
        self.canvas.pack(fill="both",expand=True)

        self.draw_background()

        frame = tk.Frame(master,bg="#ffffff")
        frame.place(relx=0.5,rely=0.55,anchor="center")

        tk.Label(
            frame,
            text="Player 1 Name",
            font=("Comic Sans MS",14),
            bg="white"
        ).pack(pady=4)

        self.p1 = tk.Entry(frame,font=("Comic Sans MS",14),justify="center")
        self.p1.insert(0,"Player 1")
        self.p1.pack(pady=4)

        tk.Label(
            frame,
            text="Player 2 Name",
            font=("Comic Sans MS",14),
            bg="white"
        ).pack(pady=4)

        self.p2 = tk.Entry(frame,font=("Comic Sans MS",14),justify="center")
        self.p2.insert(0,"Player 2")
        self.p2.pack(pady=4)

        tk.Label(
            frame,
            text="Choose a Board",
            font=("Comic Sans MS",16,"bold"),
            bg="white"
        ).pack(pady=10)

        self.board_var = tk.StringVar()
        self.board_var.set("4x8")

        self.options={
            "4x8":[4,8],
            "3x9":[3,9],
            "3x6":[3,6],
            "5x10":[5,10]
        }

        for k in self.options:

            tk.Radiobutton(
                frame,
                text=k,
                value=k,
                variable=self.board_var,
                font=("Comic Sans MS",13),
                bg="white"
            ).pack()

        self.coin_label = tk.Label(
            frame,
            text="Flip a coin to see who goes first!",
            font=("Comic Sans MS",14),
            bg="white"
        )
        self.coin_label.pack(pady=10)

        tk.Button(
            frame,
            text="Flip Coin",
            command=self.flip_coin,
            bg="#FFEB3B",
            font=("Comic Sans MS",14,"bold"),
            width=12
        ).pack(pady=5)

        tk.Button(
            frame,
            text="Start Game",
            command=self.start_game,
            bg="#4CAF50",
            fg="white",
            font=("Comic Sans MS",16,"bold"),
            width=16
        ).pack(pady=15)

        self.start_player = 0


    def draw_background(self):

        # sky
        self.canvas.create_rectangle(
            0,0,WINDOW_W,WINDOW_H,
            fill="#87CEEB",
            outline=""
        )

        # grass
        self.canvas.create_rectangle(
            0,WINDOW_H-150,
            WINDOW_W,WINDOW_H,
            fill="#7CFC00",
            outline=""
        )

        # sun
        self.canvas.create_oval(
            40,40,140,140,
            fill="yellow",
            outline=""
        )

        self.canvas.create_text(
            WINDOW_W/2,
            80,
            text="Dots & Boxes Math Game!",
            font=("Comic Sans MS",36,"bold"),
            fill="white"
        )

        # clouds
        self.draw_cloud(250,120)
        self.draw_cloud(600,100)
        self.draw_cloud(450,180)

        # flowers
        for x in range(100,800,150):
            self.draw_flower(x,WINDOW_H-120)


    def draw_cloud(self,x,y):

        for dx in [0,30,60,90]:

            self.canvas.create_oval(
                x+dx,y,
                x+dx+60,y+40,
                fill="white",
                outline=""
            )


    def draw_flower(self,x,y):

        colors=["red","purple","pink","orange","yellow"]

        for dx,dy in [(-10,0),(10,0),(0,-10),(0,10)]:

            self.canvas.create_oval(
                x+dx,y+dy,
                x+dx+10,y+dy+10,
                fill=random.choice(colors),
                outline=""
            )

        self.canvas.create_oval(
            x,y,
            x+10,y+10,
            fill="gold",
            outline=""
        )


    def flip_coin(self):

        self.start_player=random.randint(0,1)

        name=self.p1.get() if self.start_player==0 else self.p2.get()

        self.coin_label.config(text=f"{name} goes first!")


    def start_game(self):

        p1=self.p1.get()[:8] or "Player 1"
        p2=self.p2.get()[:8] or "Player 2"

        multipliers=self.options[self.board_var.get()]

        self.master.destroy()

        root=tk.Tk()
        DotsAndBoxesGame(root,[p1,p2],multipliers,self.start_player)
        root.mainloop()



class DotsAndBoxesGame:

    def __init__(self,master,player_names,multipliers,start_player):

        self.master=master
        master.title("Dots & Boxes Multiplication")
        master.geometry(f"{WINDOW_W}x{WINDOW_H}")
        master.resizable(False,False)

        self.players=player_names
        self.multipliers=multipliers
        self.current_player=start_player

        self.rows=ROWS
        self.cols=COLS

        self.width=self.cols*CELL+40
        self.height=self.rows*CELL+40

        self.canvas=tk.Canvas(master,width=self.width,height=self.height)
        self.canvas.pack(pady=20)

        ctrl=tk.Frame(master)
        ctrl.pack()

        self.info_label=tk.Label(ctrl,text="",font=("Arial",12))
        self.info_label.grid(row=0,column=0,padx=6)

        self.roll_button=tk.Button(
            ctrl,
            text="Roll d10",
            command=self.roll_die,
            bg="#4CAF50",
            fg="white",
            font=("Arial",12,"bold"),
            width=10
        )
        self.roll_button.grid(row=0,column=1,padx=6)

        tk.Label(ctrl,text="Product:",font=("Arial",12)).grid(row=0,column=2)

        self.guess_entry=tk.Entry(ctrl,width=6,font=("Arial",12))
        self.guess_entry.grid(row=0,column=3)

        self.guess_button=tk.Button(
            ctrl,
            text="Submit",
            command=self.submit_guess,
            bg="#2196F3",
            fg="white",
            font=("Arial",12,"bold")
        )
        self.guess_button.grid(row=0,column=4,padx=6)

        self.new_button=tk.Button(
            ctrl,
            text="New Game",
            command=self.return_to_menu,
            bg="#FF9800",
            fg="white",
            font=("Arial",12,"bold")
        )
        self.new_button.grid(row=0,column=5,padx=6)

        status=tk.Frame(master)
        status.pack(pady=10)

        self.turn_label=tk.Label(status,font=("Arial",14))
        self.turn_label.pack()

        self.score_label=tk.Label(status,font=("Arial",14))
        self.score_label.pack()

        self.init_game()
        self.draw_board()
        self.update_ui()


    def return_to_menu(self):

        self.master.destroy()

        root=tk.Tk()
        StartMenu(root)
        root.mainloop()


    def generate_numbers(self):

        nums=set()

        while len(nums)<ROWS*COLS:

            roll=random.randint(1,10)
            mult=random.choice(self.multipliers)

            nums.add(roll*mult)

        nums=list(nums)
        random.shuffle(nums)

        return nums


    def init_game(self):

        self.scores=[0,0]
        self.die=0
        self.allowed_product=None

        factor_numbers=self.generate_numbers()

        self.boxes={}
        idx=0

        for r in range(self.rows):
            for c in range(self.cols):

                self.boxes[(r,c)]={
                    "num":factor_numbers[idx],
                    "edges":[None,None,None,None],
                    "owner":None
                }

                idx+=1

        self.edges={}

        for r in range(self.rows):
            for c in range(self.cols):

                self._ensure_edge(('h',r,c))
                self._ensure_edge(('h',r+1,c))
                self._ensure_edge(('v',r,c))
                self._ensure_edge(('v',r,c+1))

        for r in range(self.rows):
            for c in range(self.cols):

                self.boxes[(r,c)]['edges']=[
                    ('h',r,c),
                    ('v',r,c+1),
                    ('h',r+1,c),
                    ('v',r,c)
                ]


    def _ensure_edge(self,key):

        if key not in self.edges:
            self.edges[key]={"owner":None,"canvas":None}


    def draw_board(self):

        self.canvas.delete("all")

        ox,oy=20,20

        for r in range(self.rows+1):
            for c in range(self.cols+1):

                x=ox+c*CELL
                y=oy+r*CELL

                self.canvas.create_oval(
                    x-DOT_R,y-DOT_R,
                    x+DOT_R,y+DOT_R,
                    fill="black"
                )

        for key in self.edges:

            orient,r,c=key

            if orient=='h':

                x1=ox+c*CELL+DOT_R
                y1=oy+r*CELL-EDGE_W//2
                x2=ox+(c+1)*CELL-DOT_R
                y2=oy+r*CELL+EDGE_W//2

            else:

                x1=ox+c*CELL-EDGE_W//2
                y1=oy+r*CELL+DOT_R
                x2=ox+c*CELL+EDGE_W//2
                y2=oy+(r+1)*CELL-DOT_R

            rect=self.canvas.create_rectangle(
                x1,y1,x2,y2,
                fill="lightgray",
                outline=""
            )

            self.canvas.tag_bind(rect,"<Button-1>",lambda e,k=key:self.on_edge_click(k))
            self.canvas.tag_bind(rect,"<Enter>",lambda e,r=rect:self.on_hover(r))
            self.canvas.tag_bind(rect,"<Leave>",lambda e,r=rect:self.on_leave(r))

            self.edges[key]["canvas"]=rect

        for (r,c),b in self.boxes.items():

            cx=20+c*CELL+CELL/2
            cy=20+r*CELL+CELL/2

            self.canvas.create_text(
                cx,cy,
                text=str(b["num"]),
                font=("Arial",18)
            )


    def on_hover(self,rect):

        if self.canvas.itemcget(rect,"fill")=="lightgray":
            self.canvas.itemconfig(rect,fill="green")


    def on_leave(self,rect):

        if self.canvas.itemcget(rect,"fill")=="green":
            self.canvas.itemconfig(rect,fill="lightgray")


    def roll_die(self):

        self.die=random.randint(1,10)

        m1,m2=self.multipliers

        self.info_label.config(text=f"Rolled {self.die} (×{m1} or ×{m2})")

        self.allowed_product=None
        self.guess_entry.delete(0,tk.END)


    def submit_guess(self):

        if self.die==0:
            messagebox.showinfo("Info","Roll the die first.")
            return

        val=self.guess_entry.get()

        if not val.isdigit():
            return

        guess=int(val)

        correct=[self.die*m for m in self.multipliers]

        if guess in correct:

            self.allowed_product=guess
            self.highlight_boxes(guess)

        else:

            messagebox.showinfo("Wrong","Incorrect answer.")
            self.current_player=1-self.current_player

        self.update_ui()


    def highlight_boxes(self,num):

        self.canvas.delete("hl")

        for (r,c),b in self.boxes.items():

            if b["num"]==num and b["owner"] is None:

                x1=20+c*CELL+8
                y1=20+r*CELL+8
                x2=x1+CELL-16
                y2=y1+CELL-16

                self.canvas.create_rectangle(
                    x1,y1,x2,y2,
                    outline="green",
                    width=3,
                    tags="hl"
                )


    def on_edge_click(self,key):

        if self.allowed_product is None:
            messagebox.showinfo("Info","Answer correctly first.")
            return

        if self.edges[key]["owner"] is not None:
            return

        adj=self._boxes_adjacent(key)

        allowed=False

        for b in adj:
            if b in self.boxes and self.boxes[b]["num"]==self.allowed_product:
                allowed=True

        if not allowed:
            return

        self.edges[key]["owner"]=self.current_player

        self.canvas.itemconfig(
            self.edges[key]["canvas"],
            fill=PLAYER_COLORS[self.current_player]
        )

        scored=False

        for b in adj:

            if b in self.boxes and self.boxes[b]["owner"] is None and self._box_complete(b):

                self.boxes[b]["owner"]=self.current_player
                self.scores[self.current_player]+=1
                scored=True

        self.allowed_product=None
        self.canvas.delete("hl")

        if not scored:
            self.current_player=1-self.current_player

        self.update_ui()
        self.check_game_end()


    def _boxes_adjacent(self,key):

        orient,r,c=key

        if orient=="h":
            return[(r-1,c),(r,c)]
        else:
            return[(r,c-1),(r,c)]


    def _box_complete(self,b):

        for e in self.boxes[b]["edges"]:
            if self.edges[e]["owner"] is None:
                return False

        return True


    def update_ui(self):

        self.turn_label.config(text=f"Turn: {self.players[self.current_player]}")

        self.score_label.config(
            text=f"{self.players[0]}: {self.scores[0]}    {self.players[1]}: {self.scores[1]}"
        )


    def check_game_end(self):

        for e in self.edges.values():
            if e["owner"] is None:
                return

        if self.scores[0]>self.scores[1]:
            winner=self.players[0]
        elif self.scores[1]>self.scores[0]:
            winner=self.players[1]
        else:
            winner="Tie"

        messagebox.showinfo("Game Over",f"{winner} wins!")



if __name__=="__main__":

    root=tk.Tk()
    StartMenu(root)
    root.mainloop()