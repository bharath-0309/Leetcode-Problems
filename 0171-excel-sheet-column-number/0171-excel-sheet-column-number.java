class Solution {
    public int titleToNumber(String columnTitle)
    {
       Scanner sc=new Scanner(System.in);
        int r=0;
        int x=1;
        for(int i=columnTitle.length()-1;i>=0;i--)
        {
            r=(int)(r+(columnTitle.charAt(i)-64)*x);
            x=x*26;
        }
        return r;
    }
}