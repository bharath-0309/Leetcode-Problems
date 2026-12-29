class Solution {
    public boolean checkIfPangram(String s)
    {
      int a[]=new int[26];
      int f=0;
      for(char i='a';i<='z';i++)
      {
        if(s.indexOf(i)>=0)
        {
            a[f++]=1;
        }
      }
        if(a[25]==0)
        {
            return false;
        }
        return true;
      
    }
}