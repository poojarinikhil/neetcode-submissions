class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        fleet = 0
        time = [0]*len(speed)
        #sorting the position with speed
        #[7,4,1,0] [1,2,2,1]
        #[3,3,4.5,10]
        pair = sorted(zip(position,speed),reverse=True)
        s_position = [x for x,y in pair]
        s_speed = [y for x,y in pair]
        for i in range(len(s_position)):
            time[i] = (target-s_position[i])/s_speed[i]
        
        for j in range(len(time)):
            if not stack or time[j]>stack[-1]:
                fleet+=1
                stack.append(time[j])
            
        return fleet
            
