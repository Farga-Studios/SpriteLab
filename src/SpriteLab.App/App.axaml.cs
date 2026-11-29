using Avalonia;
using Avalonia.Controls.ApplicationLifetimes;
using Avalonia.Markup.Xaml;
using SpriteLab.App.Views;

namespace SpriteLab.App;

public partial class App : Application
{
    public override void Initialize() { UiText.Initialize(); AvaloniaXamlLoader.Load(this); UiPalette.Initialize(this); }

    public override void OnFrameworkInitializationCompleted()
    {
        if (ApplicationLifetime is IClassicDesktopStyleApplicationLifetime desktop)
            desktop.MainWindow = new MainWindow();

        base.OnFrameworkInitializationCompleted();
    }
}
