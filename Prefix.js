
nums = [1,2,3,4,5]

let prefix = [nums[0]]

for (let i = 1; i < nums.length; i++){
    prefix.push( nums[i] + prefix[prefix.length-1] )
}


console.log(prefix)