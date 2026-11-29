class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        vert1={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert2={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert3={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert4={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert5={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert6={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert7={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert8={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        vert9={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        
        cube1={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube2={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube3={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube4={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube5={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube6={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube7={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube8={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
        cube9={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}

        for i in range (len(board)):
            hor={"1":0,"2":0,"3":0,"4":0,"5":0,"6":0,"7":0,"8":0,"9":0}
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue
                hor[str(board[i][j])]+= 1
                if hor[str(board[i][j])] >1:
                    return False
                
                vertical=locals()[f"vert{j+1}"]
                vertical[str(board[i][j])]+=1
                if vertical[str(board[i][j])]>1:
                    return False
                num = self.cube_identifier(i,j)
                cube=locals()[f"cube{num}"]
                cube[str(board[i][j])]+=1
                if cube[str(board[i][j])]>1:
                    return False
        return True
    
    def cube_identifier(self, i : int, j :int):
        if i in range(0,3) and j in range(0,3):
            return 1;
        if i in range(3,6) and j in range(0,3):
            return 2;
        if i in range(6,9) and j in range(0,3):
            return 3;
        if i in range(0,3) and j in range(3,6):
            return 4;
        if i in range(3,6) and j in range(3,6):
            return 5;        
        if i in range(6,9) and j in range(3,6):
            return 6;
        if i in range(0,3) and j in range(6,9):
            return 7;
        if i in range(3,6) and j in range(6,9):
            return 8;
        if i in range(6,9) and j in range(6,9):
            return 9;