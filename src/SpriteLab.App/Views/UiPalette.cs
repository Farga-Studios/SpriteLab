using Avalonia;
using Avalonia.Controls;
using Avalonia.Media;
using Avalonia.Styling;

namespace SpriteLab.App.Views;

internal static class UiPalette
{
    private static readonly string PreferencePath = Path.Combine(
        Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "SpriteLab", "preferences-theme.txt");

    public static void Initialize(Application app)
    {
        try
        {
            if (File.Exists(PreferencePath) && File.ReadAllText(PreferencePath).Trim() == "light")
                app.RequestedThemeVariant = ThemeVariant.Light;
        }
        catch (IOException) { }
        catch (UnauthorizedAccessException) { }
    }

    public static void Save(bool light)
    {
        Directory.CreateDirectory(Path.GetDirectoryName(PreferencePath)!);
        File.WriteAllText(PreferencePath, light ? "light" : "dark");
        Application.Current!.RequestedThemeVariant = light ? ThemeVariant.Light : ThemeVariant.Dark;
    }

    private static IBrush Get(string role)
    {
        var app = Application.Current!;
        return (IBrush)app.FindResource(app.ActualThemeVariant, "Suite" + role)!;
    }

    public static IBrush Window => Get("Window");
    public static IBrush Panel => Get("Panel");
    public static IBrush Viewer => Get("Viewer");
    public static IBrush Border => Get("Border");
    public static IBrush Text => Get("Text");
    public static IBrush Muted => Get("Muted");
    public static IBrush Success => Get("Success");
    public static IBrush Warning => Get("Warning");
    public static IBrush Error => Get("Error");
    public static IBrush Icon => Text;
    public static IBrush Accent => Get("Focus");
}
