from params import * # type: ignore
from case import Case # type: ignore

class Snake:
    def __init__(self, canvas, case_size=CASE_SIZE, length=INITIAL_LENGTH, color=SNAKE_COLOR): # type: ignore 
        self.canvas = canvas
        self.case_size = case_size
        self.length = length
        self.color = color
        self.previous_dir = INITIAL_PREVIOUS_DIR # type: ignore

        self.head = Case(self.canvas)
        self.head.coords = [case_size *length, 0, case_size*(length + 1), case_size]
        
        self.body = []
        for i in range(length):
            # On créé les cases du corps
            case = Case(self.canvas)
            case.coords = [case_size*i, 0, case_size*(i+1), case_size]
            # self.body.append(case) -> [0, 1]
            self.body.insert(0, case) # -> [1, 0]

        # On dessine le serpent initial
        self.draw(True)


    def draw(self, is_first_time=False):
        #On dessine la tête
        self.head.draw()

        #On dessine le corps
        if is_first_time:
            for case in self.body:
                case.draw()
        else:
            #On supprime la queue
            last = self.body.pop()
            last.delete()

    
    def move(self, current_dir):

        self.current_dir = current_dir

        previous_head = Case(self.canvas)
        self.head.copy(previous_head)
        
        if self.current_dir == 'right' and self.previous_dir != 'left':
            if self.head.coords[2] < WINDOW_WIDTH: # type: ignore
                self.head.coords[0] += self.case_size
                self.head.coords[2] += self.case_size
            else:
                return 0
        elif self.current_dir == 'left' and self.previous_dir != 'right':
            if self.head.coords[0] > 1:
                self.head.coords[0] -= self.case_size
                self.head.coords[2] -= self.case_size
            else:
                return 0
        elif self.current_dir == 'up' and self.previous_dir != 'down':
            if self.head.coords[1] > 1:
                self.head.coords[1] -= self.case_size
                self.head.coords[3] -= self.case_size
            else:
                return 0
        elif self.current_dir=='down' and self.previous_dir != 'up':
            if self.head.coords[3] < WINDOW_HEIGHT: # type: ignore
                self.head.coords[1] += self.case_size
                self.head.coords[3] += self.case_size
            else:
                return 0
        else:
            return 0
        
        # On insère l'ancienne tête comme premiere case du corps
        self.body.insert(0, previous_head)

        #On modifit la direction precedente
        self.previous_dir = self.current_dir

        #On reaffiche le serpent
        self.draw()
 
        