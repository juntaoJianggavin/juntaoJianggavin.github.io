#!/usr/bin/env python3
"""Replace all tables in index.html with LaTeX data."""
import re

# Read the original file
with open('/tmp/juntao_site/projects/Radev/index.html', 'r') as f:
    content = f.read()

# IID Noul table data from LaTeX (31 models)
iid_noul_rows = """            <tr><td>1</td><td style="text-align: left;">LLaVA-Med-7B</td><td>39.94</td><td>50.61</td><td>61.31</td><td>0.35</td><td>0.71</td></tr>
            <tr><td>2</td><td style="text-align: left;">RadFM</td><td>58.88</td><td>50.03</td><td>51.72</td><td>0.11</td><td>0.47</td></tr>
            <tr><td>3</td><td style="text-align: left;">CT-Chat</td><td>41.92</td><td>50.09</td><td>52.07</td><td>0.34</td><td>0.71</td></tr>
            <tr><td>4</td><td style="text-align: left;">M3D-Phi3-4B</td><td>47.48</td><td>54.55</td><td>57.85</td><td>0.50</td><td>1.01</td></tr>
            <tr><td>5</td><td style="text-align: left;">M3D-Llama2-7B</td><td>52.31</td><td>50.45</td><td>52.27</td><td>0.18</td><td>0.61</td></tr>
            <tr><td>6</td><td style="text-align: left;">Merlin</td><td>66.56</td><td>56.06</td><td>79.70</td><td>0.16</td><td>0.43</td></tr>
            <tr><td>7</td><td style="text-align: left;">HealthGPT-M3</td><td>43.14</td><td>49.79</td><td>55.40</td><td>0.32</td><td>0.71</td></tr>
            <tr><td>8</td><td style="text-align: left;">Med3DVLM</td><td>63.13</td><td>50.44</td><td>54.94</td><td>0.28</td><td>0.65</td></tr>
            <tr><td>9</td><td style="text-align: left;">Lingshu-7B</td><td>47.08</td><td>53.12</td><td>63.56</td><td>0.19</td><td>0.57</td></tr>
            <tr><td>10</td><td style="text-align: left;">InternVL3.5-8B</td><td>43.94</td><td>53.67</td><td>72.44</td><td>0.24</td><td>0.57</td></tr>
            <tr><td>11</td><td style="text-align: left;">Hulu-med-4B</td><td>50.71</td><td>57.72</td><td>74.71</td><td>0.13</td><td>0.47</td></tr>
            <tr><td>12</td><td style="text-align: left;">Hulu-med-7B</td><td>64.67</td><td>61.73</td><td>78.71</td><td>0.07</td><td>0.41</td></tr>
            <tr><td>13</td><td style="text-align: left;">MedGemma-1.5-4B</td><td>40.26</td><td>50.00</td><td>67.52</td><td>0.57</td><td>1.12</td></tr>
            <tr><td>14</td><td style="text-align: left;">MedGemma-2-E4B</td><td>54.60</td><td>51.90</td><td>64.24</td><td>0.21</td><td>0.58</td></tr>
            <tr><td>15</td><td style="text-align: left;">Qwen3.5-4B</td><td>53.16</td><td>58.44</td><td>75.02</td><td>0.15</td><td>0.51</td></tr>
            <tr><td>16</td><td style="text-align: left;">Qwen3.5-9B</td><td>57.90</td><td>63.08</td><td>76.58</td><td>0.09</td><td>0.44</td></tr>
            <tr><td>17</td><td style="text-align: left;">OmniCT-3B</td><td>44.79</td><td>52.28</td><td>56.73</td><td>0.16</td><td>0.54</td></tr>
            <tr><td>18</td><td style="text-align: left;">OmniCT-7B</td><td>44.86</td><td>51.86</td><td>53.20</td><td>0.18</td><td>0.56</td></tr>
            <tr><td>19</td><td style="text-align: left;">HealthGPT-Pro-4B</td><td>70.96</td><td>65.90</td><td>76.68</td><td>0.10</td><td>0.41</td></tr>
            <tr><td>20</td><td style="text-align: left;">HealthGPT-Pro-8B</td><td>62.03</td><td>68.04</td><td>77.31</td><td>0.02</td><td>0.45</td></tr>
            <tr><td>21</td><td style="text-align: left;">ClinFusion-8B</td><td>65.66</td><td>56.58</td><td>64.68</td><td>0.08</td><td>0.44</td></tr>
            <tr><td>22</td><td style="text-align: left;">GPT-5.4</td><td>70.23</td><td>69.24</td><td>-</td><td>-</td><td>-</td></tr>
            <tr><td>23</td><td style="text-align: left;">Sage-Med-Preview</td><td>64.14</td><td>57.57</td><td>74.91</td><td>0.16</td><td>0.48</td></tr>
            <tr><td>24</td><td style="text-align: left;">OmniMed-Jev</td><td>59.68</td><td>50.55</td><td>50.66</td><td>0.39</td><td>0.78</td></tr>
            <tr><td>25</td><td style="text-align: left;">Intern-Decision-2B</td><td>56.81</td><td>60.04</td><td>70.13</td><td>0.02</td><td>0.49</td></tr>
            <tr><td>26</td><td style="text-align: left;">Intern-Decision-4B</td><td>64.57</td><td>60.42</td><td>72.04</td><td>0.03</td><td>0.43</td></tr>
            <tr><td>27</td><td style="text-align: left;">Jev-1.14</td><td>71.39</td><td>65.14</td><td>79.31</td><td>0.04</td><td>0.37</td></tr>
            <tr><td>28</td><td style="text-align: left;">GPT-6 Luna Decisions</td><td>74.62</td><td>67.53</td><td>78.45</td><td>0.21</td><td>0.45</td></tr>
            <tr><td>29</td><td style="text-align: left;"><b>Radev-0.8B (ours)</b></td><td>90.17</td><td>72.01</td><td>87.28</td><td>0.01</td><td>0.14</td></tr>
            <tr><td>30</td><td style="text-align: left;"><b>Radev-2B (ours)</b></td><td>90.35</td><td>73.51</td><td>88.33</td><td>0.01</td><td>0.14</td></tr>
            <tr><td>31</td><td style="text-align: left;"><b>Radev-4B (ours)</b></td><td><b>90.62</b></td><td><b>75.39</b></td><td>88.06</td><td>0.01</td><td><b>0.14</b></td></tr>"""

# IID Choice table data from LaTeX (31 models)
iid_choice_rows = """            <tr><td style="text-align: left;">LLaVA-Med-7B</td><td>19.69</td><td>49.82</td><td>50.15</td><td>0.42</td><td>1.05</td></tr>
            <tr><td style="text-align: left;">RadFM</td><td>39.36</td><td>49.92</td><td>50.42</td><td>0.25</td><td>0.89</td></tr>
            <tr><td style="text-align: left;">CT-Chat</td><td>22.30</td><td>50.21</td><td>52.22</td><td>0.41</td><td>1.11</td></tr>
            <tr><td style="text-align: left;">M3D-Phi3-4B</td><td>9.71</td><td>50.01</td><td>50.95</td><td>0.85</td><td>1.72</td></tr>
            <tr><td style="text-align: left;">M3D-Llama2-7B</td><td>8.72</td><td>50.01</td><td>50.39</td><td>0.81</td><td>1.67</td></tr>
            <tr><td style="text-align: left;">Merlin</td><td>38.22</td><td>50.56</td><td>61.49</td><td>0.14</td><td>0.77</td></tr>
            <tr><td style="text-align: left;">HealthGPT-M3</td><td>23.12</td><td>50.19</td><td>52.93</td><td>0.25</td><td>0.89</td></tr>
            <tr><td style="text-align: left;">Med3DVLM</td><td>28.74</td><td>50.89</td><td>52.75</td><td>0.52</td><td>1.21</td></tr>
            <tr><td style="text-align: left;">Lingshu-7B</td><td>20.79</td><td>52.34</td><td>58.33</td><td>0.27</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">InternVL3.5-8B</td><td>20.23</td><td>49.34</td><td>49.62</td><td>0.48</td><td>1.16</td></tr>
            <tr><td style="text-align: left;">Hulu-med-4B</td><td>30.31</td><td>52.86</td><td>64.08</td><td>0.27</td><td>0.94</td></tr>
            <tr><td style="text-align: left;">Hulu-med-7B</td><td>29.00</td><td>56.00</td><td>67.44</td><td>0.17</td><td>0.83</td></tr>
            <tr><td style="text-align: left;">MedGemma-1.5-4B</td><td>38.70</td><td>50.51</td><td>55.07</td><td>0.35</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">MedGemma-2-E4B</td><td>24.46</td><td>50.42</td><td>53.70</td><td>0.46</td><td>1.08</td></tr>
            <tr><td style="text-align: left;">Qwen3.5-4B</td><td>29.69</td><td>52.54</td><td>64.87</td><td>0.29</td><td>0.92</td></tr>
            <tr><td style="text-align: left;">Qwen3.5-9B</td><td>36.64</td><td>54.52</td><td>67.60</td><td>0.24</td><td>0.79</td></tr>
            <tr><td style="text-align: left;">OmniCT-3B</td><td>23.79</td><td>50.25</td><td>55.46</td><td>0.37</td><td>1.00</td></tr>
            <tr><td style="text-align: left;">OmniCT-7B</td><td>19.44</td><td>50.57</td><td>54.89</td><td>0.33</td><td>0.97</td></tr>
            <tr><td style="text-align: left;">HealthGPT-Pro-4B</td><td>37.50</td><td>55.73</td><td>69.57</td><td>0.07</td><td>0.74</td></tr>
            <tr><td style="text-align: left;">HealthGPT-Pro-8B</td><td>35.93</td><td>55.89</td><td>67.80</td><td>0.08</td><td>0.76</td></tr>
            <tr><td style="text-align: left;">ClinFusion-8B</td><td>37.65</td><td>51.26</td><td>56.51</td><td>0.11</td><td>0.72</td></tr>
            <tr><td style="text-align: left;">GPT-5.4</td><td>45.92</td><td>64.31</td><td>-</td><td>-</td><td>-</td></tr>
            <tr><td style="text-align: left;">Sage-Med-Preview</td><td>38.35</td><td>57.93</td><td>70.40</td><td>0.18</td><td>0.78</td></tr>
            <tr><td style="text-align: left;">OmniMed-Jev</td><td>36.06</td><td>51.39</td><td>57.91</td><td>0.37</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">Intern-Decision-2B</td><td>38.05</td><td>58.92</td><td>68.82</td><td>0.03</td><td>0.72</td></tr>
            <tr><td style="text-align: left;">Intern-Decision-4B</td><td>45.49</td><td>57.37</td><td>65.17</td><td>0.02</td><td>0.68</td></tr>
            <tr><td style="text-align: left;">Jev-1.14</td><td>50.99</td><td>58.52</td><td>71.78</td><td>0.02</td><td>0.63</td></tr>
            <tr><td style="text-align: left;">GPT-6 Luna Decisions</td><td>53.36</td><td>67.08</td><td>78.95</td><td>0.20</td><td>0.68</td></tr>
            <tr><td style="text-align: left;"><b>Radev-0.8B (ours)</b></td><td>71.63</td><td>62.80</td><td>82.14</td><td>0.02</td><td>0.40</td></tr>
            <tr><td style="text-align: left;"><b>Radev-2B (ours)</b></td><td>72.13</td><td>63.63</td><td>83.61</td><td>0.02</td><td>0.40</td></tr>
            <tr><td style="text-align: left;"><b>Radev-4B (ours)</b></td><td><b>72.24</b></td><td><b>65.04</b></td><td><b>83.77</b></td><td><b>0.01</b></td><td><b>0.39</b></td></tr>"""

# IID Score table data from LaTeX (31 models)
iid_score_rows = """            <tr><td style="text-align: left;">LLaVA-Med-7B</td><td>0.75</td><td>0.14</td><td>0.15</td><td>0.19</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">RadFM</td><td>0.93</td><td>0.21</td><td>0.07</td><td>0.54</td><td>1.19</td></tr>
            <tr><td style="text-align: left;">CT-Chat</td><td>0.96</td><td>0.18</td><td>-0.08</td><td>0.46</td><td>1.03</td></tr>
            <tr><td style="text-align: left;">M3D-Phi3-4B</td><td>0.99</td><td>0.21</td><td>0.11</td><td>0.51</td><td>1.13</td></tr>
            <tr><td style="text-align: left;">M3D-Llama2-7B</td><td>1.00</td><td>0.22</td><td>-0.01</td><td>0.60</td><td>1.32</td></tr>
            <tr><td style="text-align: left;">Merlin</td><td>0.70</td><td>0.14</td><td>0.13</td><td>0.24</td><td>0.89</td></tr>
            <tr><td style="text-align: left;">HealthGPT-M3</td><td>1.04</td><td>0.18</td><td>0.06</td><td>0.12</td><td>0.83</td></tr>
            <tr><td style="text-align: left;">Med3DVLM</td><td>0.80</td><td>0.17</td><td>0.29</td><td>0.44</td><td>1.04</td></tr>
            <tr><td style="text-align: left;">Lingshu-7B</td><td>1.33</td><td>0.22</td><td>0.19</td><td>0.19</td><td>0.89</td></tr>
            <tr><td style="text-align: left;">InternVL3.5-8B</td><td>1.05</td><td>0.17</td><td>-0.02</td><td>0.09</td><td>0.78</td></tr>
            <tr><td style="text-align: left;">Hulu-med-4B</td><td>1.06</td><td>0.17</td><td>0.24</td><td>0.11</td><td>0.80</td></tr>
            <tr><td style="text-align: left;">Hulu-med-7B</td><td>1.39</td><td>0.24</td><td>0.22</td><td>0.25</td><td>0.95</td></tr>
            <tr><td style="text-align: left;">MedGemma-1.5-4B</td><td>1.07</td><td>0.19</td><td>0.19</td><td>0.27</td><td>0.94</td></tr>
            <tr><td style="text-align: left;">MedGemma-2-E4B</td><td>0.60</td><td>0.12</td><td>0.02</td><td>0.28</td><td>0.84</td></tr>
            <tr><td style="text-align: left;">Qwen3.5-4B</td><td>1.12</td><td>0.19</td><td>0.23</td><td>0.14</td><td>0.85</td></tr>
            <tr><td style="text-align: left;">Qwen3.5-9B</td><td>1.27</td><td>0.22</td><td>0.19</td><td>0.16</td><td>0.88</td></tr>
            <tr><td style="text-align: left;">OmniCT-3B</td><td>1.17</td><td>0.21</td><td>0.07</td><td>0.30</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">OmniCT-7B</td><td>0.88</td><td>0.15</td><td>0.02</td><td>0.19</td><td>0.81</td></tr>
            <tr><td style="text-align: left;">HealthGPT-Pro-4B</td><td>1.05</td><td>0.17</td><td>0.30</td><td>0.13</td><td>0.80</td></tr>
            <tr><td style="text-align: left;">HealthGPT-Pro-8B</td><td>0.93</td><td>0.15</td><td>0.34</td><td>0.09</td><td>0.77</td></tr>
            <tr><td style="text-align: left;">ClinFusion-8B</td><td>1.02</td><td>0.17</td><td>0.22</td><td>0.09</td><td>0.81</td></tr>
            <tr><td style="text-align: left;">GPT-5.4</td><td>0.75</td><td>-</td><td>0.46</td><td>-</td><td>-</td></tr>
            <tr><td style="text-align: left;">Sage-Med-Preview</td><td>0.77</td><td>0.14</td><td>0.39</td><td>0.14</td><td>0.77</td></tr>
            <tr><td style="text-align: left;">OmniMed-Jev</td><td>0.79</td><td>0.17</td><td>0.11</td><td>0.31</td><td>0.93</td></tr>
            <tr><td style="text-align: left;">Intern-Decision-2B</td><td>0.57</td><td>0.10</td><td>0.40</td><td>0.07</td><td>0.68</td></tr>
            <tr><td style="text-align: left;">Intern-Decision-4B</td><td>0.52</td><td>0.10</td><td>0.35</td><td>0.13</td><td>0.73</td></tr>
            <tr><td style="text-align: left;">Jev-1.14</td><td>0.60</td><td>0.12</td><td>0.36</td><td>0.21</td><td>0.79</td></tr>
            <tr><td style="text-align: left;">GPT-6 Luna Decisions</td><td>0.68</td><td>0.14</td><td>0.46</td><td>0.41</td><td>0.96</td></tr>
            <tr><td style="text-align: left;"><b>Radev-0.8B (ours)</b></td><td>0.40</td><td>0.06</td><td>0.60</td><td>0.01</td><td>0.41</td></tr>
            <tr><td style="text-align: left;"><b>Radev-2B (ours)</b></td><td><b>0.38</b></td><td><b>0.06</b></td><td>0.57</td><td>0.03</td><td>0.40</td></tr>
            <tr><td style="text-align: left;"><b>Radev-4B (ours)</b></td><td>0.39</td><td>0.06</td><td>0.60</td><td>0.03</td><td>0.40</td></tr>"""

# OOD table data from LaTeX (25 models)
ood_rows = """            <tr><td style="text-align: left;">LLaVA-Med-7B</td><td>35.80</td><td>55.80</td><td>17.60</td><td>58.50</td><td>0.65</td><td>0.15</td></tr>
            <tr><td style="text-align: left;">RadFM</td><td>55.70</td><td>43.50</td><td>55.40</td><td>46.00</td><td>0.58</td><td>0.13</td></tr>
            <tr><td style="text-align: left;">CT-Chat</td><td>40.00</td><td>39.70</td><td>8.90</td><td>51.30</td><td>1.44</td><td>0.23</td></tr>
            <tr><td style="text-align: left;">M3D-Llama2-7B</td><td>41.80</td><td>53.10</td><td>15.70</td><td>51.40</td><td>0.99</td><td>0.22</td></tr>
            <tr><td style="text-align: left;">Merlin</td><td>61.30</td><td>69.90</td><td>11.20</td><td>62.70</td><td>0.50</td><td>0.14</td></tr>
            <tr><td style="text-align: left;">HealthGPT-M3</td><td>42.30</td><td>47.90</td><td>22.60</td><td>50.60</td><td>1.13</td><td>0.19</td></tr>
            <tr><td style="text-align: left;">Med3DVLM</td><td>56.40</td><td>60.30</td><td>9.10</td><td>53.90</td><td>0.91</td><td>0.20</td></tr>
            <tr><td style="text-align: left;">Lingshu-7B</td><td>41.54</td><td>62.30</td><td>15.86</td><td>58.22</td><td>1.61</td><td>0.27</td></tr>
            <tr><td style="text-align: left;">InternVL3.5-8B</td><td>42.00</td><td>64.70</td><td>18.10</td><td>56.70</td><td>0.95</td><td>0.16</td></tr>
            <tr><td style="text-align: left;">Hulu-med-7B</td><td>64.90</td><td>66.20</td><td>19.60</td><td>71.40</td><td>1.42</td><td>0.24</td></tr>
            <tr><td style="text-align: left;">Qwen3.5-9B</td><td>54.31</td><td>65.60</td><td>25.34</td><td>61.76</td><td>1.19</td><td>0.19</td></tr>
            <tr><td style="text-align: left;">OmniCT-7B</td><td>41.80</td><td>45.40</td><td>14.00</td><td>57.00</td><td>0.94</td><td>0.15</td></tr>
            <tr><td style="text-align: left;">HealthGPT-Pro-8B</td><td>56.70</td><td>71.60</td><td>35.00</td><td>70.20</td><td>0.99</td><td>0.16</td></tr>
            <tr><td style="text-align: left;">ClinFusion-8B</td><td>55.73</td><td>47.40</td><td>58.18</td><td>57.17</td><td>1.14</td><td>0.18</td></tr>
            <tr><td style="text-align: left;">MedGemma-1.5-4B</td><td>39.95</td><td>56.73</td><td>44.94</td><td>56.99</td><td>0.84</td><td>0.15</td></tr>
            <tr><td style="text-align: left;">MedGemma-2-E4B</td><td>58.24</td><td>56.20</td><td>26.34</td><td>51.21</td><td>0.37</td><td>0.11</td></tr>
            <tr><td style="text-align: left;">Sage-Med-Preview</td><td>63.40</td><td>70.11</td><td>27.59</td><td>63.95</td><td>0.62</td><td>0.12</td></tr>
            <tr><td style="text-align: left;">GPT-5.4</td><td>63.93</td><td>-</td><td>36.70</td><td>-</td><td>0.76</td><td>-</td></tr>
            <tr><td style="text-align: left;">OmniMed-Jev</td><td>59.90</td><td>43.80</td><td>54.20</td><td>61.80</td><td>0.56</td><td>0.12</td></tr>
            <tr><td style="text-align: left;">Intern-Decision-4B</td><td>63.30</td><td>64.60</td><td>53.70</td><td>58.60</td><td>0.32</td><td>0.11</td></tr>
            <tr><td style="text-align: left;">Jev-1.14</td><td>62.90</td><td>71.70</td><td>53.30</td><td>67.90</td><td>0.50</td><td>0.12</td></tr>
            <tr><td style="text-align: left;">GPT-6 Luna Decisions</td><td>67.30</td><td>74.60</td><td>53.60</td><td>79.00</td><td>0.75</td><td>0.17</td></tr>
            <tr><td style="text-align: left;"><b>Radev-0.8B (ours)</b></td><td>70.60</td><td>76.70</td><td>69.16</td><td>76.03</td><td><b>0.30</b></td><td><b>0.03</b></td></tr>
            <tr><td style="text-align: left;"><b>Radev-2B (ours)</b></td><td><b>73.37</b></td><td>78.64</td><td>70.16</td><td>77.15</td><td>0.31</td><td>0.04</td></tr>
            <tr><td style="text-align: left;"><b>Radev-4B (ours)</b></td><td>72.61</td><td><b>79.81</b></td><td><b>70.29</b></td><td><b>82.40</b></td><td>0.32</td><td>0.04</td></tr>"""

# Replace IID Noul table tbody
pattern_noul = r'(<table class="js-sort-table leaderboard-table" id="results-iid-noul".*?<tbody>)(.*?)(</tbody>)'
content = re.sub(pattern_noul, f'\\1\n{iid_noul_rows}\n            \\3', content, flags=re.DOTALL)

# Replace IID Choice table tbody
pattern_choice = r'(<table class="js-sort-table leaderboard-table" id="results-iid-choice".*?<tbody>)(.*?)(</tbody>)'
content = re.sub(pattern_choice, f'\\1\n{iid_choice_rows}\n            \\3', content, flags=re.DOTALL)

# Replace IID Score table tbody
pattern_score = r'(<table class="js-sort-table leaderboard-table" id="results-iid-score".*?<tbody>)(.*?)(</tbody>)'
content = re.sub(pattern_score, f'\\1\n{iid_score_rows}\n            \\3', content, flags=re.DOTALL)

# Replace OOD table tbody
pattern_ood = r'(<table class="js-sort-table leaderboard-table" id="results-ood".*?<tbody>)(.*?)(</tbody>)'
content = re.sub(pattern_ood, f'\\1\n{ood_rows}\n            \\3', content, flags=re.DOTALL)

# Write the updated file
with open('/tmp/juntao_site/projects/Radev/index.html', 'w') as f:
    f.write(content)

print("All tables updated successfully!")
