class Solution {
    public boolean checkIfPangram(String s)
    {
      
      int f=0;
      for(char i='a';i<='z';i++)
      {
        if(s.indexOf(i)>=0)
        {
            f++;
        }
      }
       return f==26;
      
    }
}