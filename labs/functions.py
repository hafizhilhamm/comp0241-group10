import numpy as np
# the goal of this routine is to return the minimum cost dynamic programming
# solution given a set of unary and pairwise costs
def dynamicProgram(unaryCosts, pairwiseCosts):

    # count number of positions (i.e. pixels in the scanline), and nodes at each
    # position (i.e. the number of distinct possible disparities at each position)
    nNodesPerPosition = len(unaryCosts)
    nPosition = len(unaryCosts[0])

    # define minimum cost matrix - each element will eventually contain
    # the minimum cost to reach this node from the left hand side.
    # We will update it as we move from left to right
    minimumCost = np.zeros([nNodesPerPosition, nPosition])

    # define parent matrix - each element will contain the (vertical) index of
    # the node that preceded it on the path.  Since the first column has no
    # parents, we will leave it set to zeros.
    parents = np.zeros([nNodesPerPosition, nPosition])

    # FORWARD PASS

    # TODO:  fill in first column of minimum cost matrix
    
    # First position has no previous pixel, so there is no pairwise cost.
    # The minimum cost to reach each node is just its unary cost.
    minimumCost[:, 0] = unaryCosts[:, 0]

    # Now run through each position (column)
    for cPosition in range(1,nPosition):
        # run through each node (element of column)
        for cNode in range(nNodesPerPosition):
            # now we find the costs of all paths from the previous column to this node
            possPathCosts = np.zeros([nNodesPerPosition,1])
            for cPrevNode in range(nNodesPerPosition):
                # TODO  - fill in elements of possPathCosts
                
                # Cost of reaching this node from cPrevNode:
                # best cost to cPrevNode + jump cost + this node's unary cost
                possPathCosts[cPrevNode,0] = (minimumCost[cPrevNode, cPosition-1]
                                              + pairwiseCosts[cPrevNode, cNode]
                                              + unaryCosts[cNode, cPosition])

            # TODO - find the minimum of the possible paths 
            
            # find the cheapest way in, and which previous node it came from
            minCost = np.min(possPathCosts)
            ind = np.argmin(possPathCosts)
            
            # Assertion to check that there is only one minimum cost.
            # assert(len(np.where(possPathCosts == minCost)[0]) == 1)

            # TODO - store the minimum cost in the minimumCost matrix
            
            # save the cheapest cost to reach this node
            minimumCost[cNode, cPosition] = minCost
            
            # TODO - store the parent index in the parents matrix
            
            # save which previous node that cheapest path came from
            parents[cNode, cPosition] = ind

    #BACKWARD PASS

    #we will now fill in the bestPath vector
    bestPath = np.zeros([nPosition,1])
    
    #TODO  - find the index of the overall minimum cost from the last column and put this
    #into the last entry of best path
    
    # the best path ends at the cheapest node in the last column
    minCost = np.min(minimumCost[:, -1])
    minInd = np.argmin(minimumCost[:, -1])
    bestPath[-1] = minInd

    # TODO - find the parent of the node you just found
    
    # look up which node in the column before led to the last node
    bestParent = parents[minInd, -1]

    # run backwards through the cost matrix tracing the best patch
    for cPosition in range(nPosition-2,-1,-1):
        # TODO - work through matrix backwards, updating bestPath by tracing parents
        
        # write the parent into the path for this pixel
        bestPath[cPosition] = bestParent

        # look up where that node came from, for the next step back
        bestParent = parents[int(bestParent), cPosition]

    # TODO: REMOVE THIS WHEN YOU ARE DONE
    #bestPath = np.floor(np.random.random(nPosition)*nNodesPerPosition)
    return bestPath


def dynamicProgramVec(unaryCosts, pairwiseCosts):
    
    # same preprocessing code
    
    # count number of positions (i.e. pixels in the scanline), and nodes at each
    # position (i.e. the number of distinct possible disparities at each position)
    nNodesPerPosition = len(unaryCosts)
    nPosition = len(unaryCosts[0])

    # define minimum cost matrix - each element will eventually contain
    # the minimum cost to reach this node from the left hand side.
    # We will update it as we move from left to right
    minimumCost = np.zeros([nNodesPerPosition, nPosition])



    # TODO: fill this function in. (hint use tiling and perform calculations columnwise with matricies)

    # TODO: REMOVE THIS WHEN YOU ARE DONE
    bestPath = np.floor(np.random.random(nPosition)*nNodesPerPosition)

    return bestPath